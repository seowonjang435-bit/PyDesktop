const initialTree = JSON.parse(atob("__PYDESKTOP_TREE__"));
const debugMode = __PYDESKTOP_DEBUG__;
const nodes = new Map();

function toCssName(name) {
  return name.replaceAll("_", "-");
}

function applyStyle(element, style) {
  if (!style) return;
  Object.entries(style).forEach(([key, value]) => {
    if (key === "disabled") {
      element.disabled = Boolean(value);
      return;
    }
    if (key === "visibility") {
      element.style.visibility = String(value);
      return;
    }
    element.style[toCssName(key)] = typeof value === "number" ? `${value}px` : String(value);
  });
}

function callPython(eventId, eventName, value) {
  if (!window.pywebview || !window.pywebview.api) {
    showError("BridgeError", "Python bridge is not ready", "runtime", eventName);
    return;
  }
  window.pywebview.api.event(eventId, eventName, value);
}

function showError(errorType, message, component, eventName, trace) {
  if (!debugMode && !message) return;
  const overlay = document.getElementById("error-overlay");
  overlay.hidden = false;
  overlay.textContent = `${errorType}: ${message}\nComponent: ${component}\nEvent: ${eventName}${trace ? `\n\n${trace}` : ""}`;
}

function elementFor(node) {
  switch (node.type) {
    case "window":
    case "column":
    case "slot":
      return document.createElement("div");
    case "row":
      return document.createElement("div");
    case "text":
      return document.createElement("span");
    case "button":
      return document.createElement("button");
    case "input":
      return document.createElement("input");
    case "image":
      return document.createElement("img");
    case "spacer":
      return document.createElement("div");
    default:
      return document.createElement("div");
  }
}

function render(node) {
  const element = elementFor(node);
  element.dataset.nodeId = node.id;
  element.className = `pd-${node.type}`;
  nodes.set(node.id, element);
  updateProps(element, node.props || {});
  (node.children || []).forEach((child) => element.appendChild(render(child)));
  return element;
}

function unregisterTree(element) {
  element.querySelectorAll("[data-node-id]").forEach((child) => nodes.delete(child.dataset.nodeId));
}

function updateProps(element, props) {
  Object.entries(props).forEach(([key, value]) => {
    switch (key) {
      case "value":
        if (element.tagName === "INPUT") element.value = String(value);
        else element.textContent = String(value);
        break;
      case "label":
        element.textContent = String(value);
        break;
      case "placeholder":
        element.placeholder = String(value);
        break;
      case "source":
        element.src = String(value);
        break;
      case "alt":
        element.alt = String(value);
        break;
      case "style":
        applyStyle(element, value);
        break;
      case "on_click":
        element.onclick = () => callPython(String(value), key);
        break;
      case "on_change":
        element.oninput = () => callPython(String(value), key, element.value);
        break;
      case "on_submit":
        element.onkeydown = (event) => {
          if (event.key === "Enter") callPython(String(value), key, element.value);
        };
        break;
      case "on_focus":
        element.onfocus = () => callPython(String(value), key, element.value);
        break;
      case "on_blur":
        element.onblur = () => callPython(String(value), key, element.value);
        break;
      default:
        break;
    }
  });
}

window.PyDesktop = {
  applyPatch(patch) {
    if (patch.operation === "show_error") {
      showError(
        patch.props.error_type,
        patch.props.message,
        patch.props.component,
        patch.props.event_name,
        patch.props.traceback,
      );
      return;
    }
    const element = nodes.get(patch.node_id);
    if (!element) {
      showError("PatchError", `Unknown node id: ${patch.node_id}`, patch.node_id, patch.operation);
      return;
    }
    switch (patch.operation) {
      case "update_props":
        updateProps(element, patch.props);
        break;
      case "replace_node":
        unregisterTree(element);
        element.replaceChildren(render(patch.props.tree));
        break;
      case "append_child":
        element.appendChild(render(patch.props.tree));
        break;
      case "insert_child":
        element.insertBefore(render(patch.props.tree), element.children[patch.props.index] || null);
        break;
      case "remove_child": {
        const child = nodes.get(patch.props.node_id);
        if (!child || child.parentElement !== element) {
          showError("PatchError", `Unknown child id: ${patch.props.node_id}`, patch.node_id, patch.operation);
          return;
        }
        child.remove();
        nodes.delete(patch.props.node_id);
        break;
      }
      default:
        showError("PatchError", `Unsupported operation: ${patch.operation}`, patch.node_id, patch.operation);
        break;
    }
  },
};

document.getElementById("app").appendChild(render(initialTree));
