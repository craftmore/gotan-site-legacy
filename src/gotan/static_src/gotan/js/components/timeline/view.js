import { AbstractView } from 'abstracts';
import slick from 'slick-carousel'; // eslint-disable-line
import { WINDOW_RESIZE } from 'constants';
import { Radio } from 'utils/radio';
import $ from 'jquery';

class TimelineView extends AbstractView {
    ui = {
        sliderDots: '[data-slider-dots]',
        slider: '[data-slider]',
    };

    initialize() {
        this.listenTo(Radio.viewport, WINDOW_RESIZE, this._rerenderSlick);
    }

    _rerenderSlick() {
        const mobile = 992;
        // Dots
        this.ui.sliderDots.slick({
            slidesToShow: 6,
            slidesToScroll: 1,
            asNavFor: '.timeline-slider',
            arrows: false,
            centerMode: false,
            focusOnSelect: true,
            mobileFirst: true,
            infinite: false,
            responsive: [
                {
                    breakpoint: mobile,
                    settings: {
                        slidesToShow: 4,
                    },
                },
            ],
        });

        // Slider
        this.ui.slider.slick({
            slidesToShow: 1,
            slidesToScroll: 1,
            asNavFor: '.timeline-nav',
            centerPadding: '10px',
            centerMode: true,
            cssEase: 'ease',
            edgeFriction: 0.5,
            mobileFirst: true,
            infinite: false,
            speed: 500,
            arrows: false,
            responsive: [
                {
                    breakpoint: mobile,
                    settings: {
                        arrows: true,
                        centerPadding: '50px',
                    },
                },
            ],
        });
        $('.slick-arrow').addClass('u-mask u-mask--button');
    }
}

export default TimelineView;
