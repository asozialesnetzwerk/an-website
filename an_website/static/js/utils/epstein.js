// @license magnet:?xt=urn:btih:0b31508aeb0634b347b8270c7bee4d411b5d4109&dn=agpl-3.0.txt AGPL-3.0-or-later
function x(r){var c,d;let n=document.createNodeIterator(r,NodeFilter.SHOW_TEXT),o=[];for(let e=n.nextNode();e!=null;e=n.nextNode()){let t=e.textContent;!t||/^\s+$/.exec(t)||((d=(c=e.parentElement)==null?void 0:c.childNodes.length)!=null?d:0)<=1||o.push(e)}for(let e of o){let t=e.parentNode;if(t==null)continue;let s=e.textContent,l=e.nextSibling;t.removeChild(e);let i=document.createElement("span");i.innerText=s,t.insertBefore(i,l)}}x(document.body);
// @license-end
//# sourceMappingURL=epstein.js.map
