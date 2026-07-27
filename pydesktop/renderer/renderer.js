const initialTree = __PYDESKTOP_TREE__;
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
  if (!window.pywebview || !window.pywebview.api) return;
  window.pywebview.api.event(eventId, eventName, value);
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
      const overlay = document.getElementById("error-overlay");
      overlay.hidden = false;
      overlay.textContent = `${patch.props.error_type}: ${patch.props.message}\nComponent: ${patch.props.component}\nEvent: ${patch.props.event_name}\n\n${patch.props.traceback}`;
      return;
    }
    const element = nodes.get(patch.node_id);
    if (!element) return;
    if (patch.operation === "update_props") updateProps(element, patch.props);
    if (patch.operation === "replace_node") {
      element.replaceChildren(render(patch.props.tree));
    }
  },
};

document.getElementById("app").appendChild(render(initialTree));
