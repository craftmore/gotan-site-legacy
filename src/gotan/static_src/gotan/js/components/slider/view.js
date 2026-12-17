import slick from 'slick-carousel'; // eslint-disable-line
import { AbstractView } from 'abstracts';
import { WINDOW_RESIZE } from 'constants';
import { Radio } from 'utils/radio';

class SliderView extends AbstractView {
    ui = {
        sliderCards: '[data-slider-cards]',
    };

    initialize() {
        this.listenTo(Radio.viewport, WINDOW_RESIZE, this._rerenderSlick);
    }

    _rerenderSlick() {
        this.ui.sliderCards.slick({
            slidesToShow: 1,
            slidesToScroll: 1,
            arrows: false,
            dots: true,
            mobileFirst: true,
            centerMode: true,
            responsive: [
                {
                    breakpoint: 540,
                    settings: {
                        slidesToShow: 2,
                        slidesToScroll: 1,
                    },
                },
                {
                    breakpoint: 992,
                    settings: 'unslick',
                },
            ],
        });
    }
}

export default SliderView;
