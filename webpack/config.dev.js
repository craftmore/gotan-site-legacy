import base from './config.base';

export default () => {
    const config = base('development');

    // development overrides go here
    config.watch = true;
    config.devtool = 'inline-source-map'; // See http://webpack.github.io/docs/configuration.html#devtool
    return config;
};
