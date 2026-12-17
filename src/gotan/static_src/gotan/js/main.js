import Backbone from 'backbone';

import { DefaultRouter } from 'routers';
import Window from 'utils/window';
import Video from 'utils/video';

__webpack_public_path__ = global.publicPath; // eslint-disable-line

class Application {
    constructor() {
        this.window = new Window();
        this.video = new Video();
        this.setupRouter();
    }

    setupRouter() {
        this.router = new DefaultRouter();
        Backbone.history.start({
            hashChange: false,
            pushState: true,
            root: '/',
        });
    }
}

(function boot() {
    return new Application();
}());
