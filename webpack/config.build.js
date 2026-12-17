import base from './config.base';

export default () => {
    const config = base('production');
    // production overrides go here
    return config;
};
