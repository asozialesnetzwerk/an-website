declare module "*.svg" {
    const value: string;
    export default value;
}

interface Window {
    fixElFns: undefined | ((_: HTMLElement) => void)[];
}

namespace JSX {
    interface __CanHaveChildren {
        children?: (Node | string)[];
    }
    interface ___Props {
        "id"?: string;
        "className"?: string;
        "tooltip"?: string;
        "style"?: string;
        "aria-label"?: string;
    }

    type __Events = {
        [Prop in keyof HTMLElementEventMap as `on${Prop}`]?:
            | undefined
            | ((event: HTMLElementEventMap[Prop]) => void);
    };

    type __Props = ___Props & __Events;

    interface IntrinsicElements {
        div: __CanHaveChildren & __Props;
        img: __CanHaveChildren & __Props & { src?: string; alt?: string };
        ul: __CanHaveChildren & __Props;
        li: __CanHaveChildren & __Props;
        a: __CanHaveChildren & __Props & { href?: string };
        p: __CanHaveChildren & __Props;
        button: __CanHaveChildren & __Props & { title?: string };
        span: __CanHaveChildren & __Props;
        input: __Props & {
            type: string;
            min?: string;
            max?: string;
            value?: string;
        };
        style: __CanHaveChildren;
        br: __Props;
    }

    type Element = Node | string;
}
