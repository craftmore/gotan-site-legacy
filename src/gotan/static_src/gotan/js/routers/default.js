import { Router as BackboneRouter } from 'backbone';

class Router extends BackboneRouter {
    initialize() {
        this._loadComponents();
    }

    _loadComponents() {
        this.activeComponents = [];
        const elementlist = document.querySelectorAll('[data-component]');

        [].slice.call(elementlist).forEach((el) => {
            const indexes = el.getAttribute('data-component').split('|');
            indexes.map(this._loadComponent.bind(this, el));
        });
    }

    async _loadComponent(el, component) {
        const { default: ComponentClass } = await import(
            // eslint-disable-next-line comma-dangle
            /* webpackChunkName: "components/[request]" */ `../components/${component}`
        );
        const instance = new ComponentClass(el);
        this.activeComponents.push(instance);
    }
}

export default Router;
