// @license magnet:?xt=urn:btih:0b31508aeb0634b347b8270c7bee4d411b5d4109&dn=agpl-3.0.txt AGPL-3.0-or-later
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

        if ((textNode.parentElement?.childNodes.length ?? 0) <= 1) {
            continue;
        }

        nodes.push(textNode);
    }

    for (const textNode of nodes) {
        const parent = textNode.parentNode;
        if (parent == null) {
            continue;
        }
        const content = textNode.textContent;

        const next = textNode.nextSibling;

        parent.removeChild(textNode);

        const span = document.createElement("span");
        span.innerText = content!;

        parent.insertBefore(span, next);
    }
}

fixElement(document.body);
