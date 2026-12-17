import path from 'path';
import autoprefixer from 'autoprefixer';
import CopyPlugin from 'copy-webpack-plugin';
import mqpacker from 'css-mqpacker';
import LodashModuleReplacementPlugin from 'lodash-webpack-plugin';
import flexbugs from 'postcss-flexbugs-fixes';
import SVGSpritemapPlugin from 'svg-spritemap-webpack-plugin';
import webpack from 'webpack';

import { browserslist, themes } from '../package.json';

export const source = path.resolve('./src/gotan/static_src/gotan');
export const destination = path.resolve('./src/gotan/static/gotan');

export default function (mode) {
    return {
        mode,

        entry: [
            'core-js/stable',
            'regenerator-runtime/runtime',
            'objectFitPolyfill',
            path.join(source, 'js', 'main.js'),
            ...themes.map((theme) => path.join(source, 'scss', theme, `${theme}.scss`)),
        ],

        module: {
            rules: [
                {
                    test: /\.js$/,
                    exclude: [/node_modules/],
                    use: [
                        {
                            loader: 'babel-loader',
                            options: {
                                presets: [
                                    [
                                        '@babel/preset-env',
                                        {
                                            modules: false,
                                            targets: { browsers: browserslist },
                                        },
                                    ],
                                ],
                                plugins: [
                                    ['@babel/plugin-proposal-object-rest-spread'],
                                    ['@babel/plugin-proposal-export-default-from'],
                                    ['@babel/plugin-proposal-export-namespace-from'],
                                    [
                                        '@babel/plugin-proposal-private-methods',
                                        { loose: true },
                                    ],
                                    [
                                        '@babel/plugin-proposal-private-property-in-object',
                                        { loose: true },
                                    ],
                                    [
                                        '@babel/plugin-proposal-class-properties',
                                        { loose: true },
                                    ],
                                    [
                                        '@babel/plugin-proposal-decorators',
                                        { legacy: true },
                                    ],
                                    ['@babel/plugin-syntax-dynamic-import'],
                                ],
                            },
                        },
                    ],
                },
                {
                    test: /\.scss$/,
                    use: [
                        {
                            loader: 'file-loader',
                            options: {
                                name: 'css/[name].css',
                            },
                        },
                        {
                            loader: 'extract-loader',
                        },
                        {
                            loader: 'css-loader',
                            options: {
                                url: false,
                            },
                        },
                        {
                            loader: 'postcss-loader',
                            options: {
                                postcssOptions: {
                                    plugins: () => [
                                        flexbugs,
                                        autoprefixer(browserslist),
                                        mqpacker,
                                    ],
                                },
                            },
                        },
                        {
                            loader: 'sass-loader',
                        },
                    ],
                },
            ],
        },
        output: {
            filename: 'js/[name].js',
            path: destination,
        },
        performance: {
            hints: false,
        },
        plugins: [
            new LodashModuleReplacementPlugin(),
            new SVGSpritemapPlugin(path.join(source, 'icons/**/*.svg'), {
                output: {
                    filename: path.join(
                        '../../templates/gotan',
                        '_generated',
                        'spritemap.html',
                    ),
                    svgo: true,
                },
                sprite: {
                    generate: {
                        title: false,
                    },
                },
                styles: path.join(source, 'scss/main/_generated/_sprites.scss'),
            }),
            new webpack.DefinePlugin({
                'process.env': {
                    NODE_ENV: JSON.stringify(mode),
                },
            }),
            new webpack.ProvidePlugin({
                $: 'jquery',
                jQuery: 'jquery',
                _: 'lodash',
            }),
            new CopyPlugin({
                patterns: [
                    {
                        from: path.join(source, 'assets'),
                        to: path.join(destination, 'assets'),
                    },
                ],
            }),
            new webpack.NoEmitOnErrorsPlugin(),
        ],
    };
}
