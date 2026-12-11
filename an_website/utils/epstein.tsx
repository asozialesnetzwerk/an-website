// @license magnet:?xt=urn:btih:0b31508aeb0634b347b8270c7bee4d411b5d4109&dn=agpl-3.0.txt AGPL-3.0-or-later
import { d as document } from "@utils/utils.js";

function fixElement(element: HTMLElement): void {
    const docIterator = document.createNodeIterator(
        element,
        NodeFilter.SHOW_TEXT,
    );

    const nodes: Node[] = [];

    for (
        let textNode = docIterator.nextNode();
        textNode != null;
        textNode = docIterator.nextNode()
    ) {
        const content = textNode.textContent;

        if (!content || /^\s+$/.exec(content)) {
            continue;
        }

        console.debug(textNode, textNode.parentElement?.childNodes);
        if ((textNode.parentElement?.childNodes.length ?? 0) <= 1) {
            continue; // no need to replace text nodes that are alone
        }

        nodes.push(textNode);
    }

    console.debug(nodes);

    for (const textNode of nodes) {
        const parent = textNode.parentNode;
        if (parent == null) {
            continue;
        }
        const content = textNode.textContent ?? "";

        const lines = content.split("\n");

        const next = textNode.nextSibling;

        parent.removeChild(textNode);

        const span: HTMLElement = document.createElement("span");
        if (lines.length === 1) {
            span.innerText = lines[0]!;
        } else {
            for (let i = 0; i < lines.length; ++i) {
                if (i) {
                    span.append(<br></br>);
                }
                const line = lines[i]!;
                if (line) {
                    span.append(<span>{[line]}</span>);
                }
            }
        }

        console.debug("inserting", span);
        parent.insertBefore(span, next);
    }
}

fixElement(document.body);

window.fixElFns ??= [];
window.fixElFns.push(fixElement);
