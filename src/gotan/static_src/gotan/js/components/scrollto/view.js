import { AbstractView } from 'abstracts';
import $ from 'jquery';

class ScrolltoView extends AbstractView {
    events() {
        return {
            'click [data-scroll-button]': 'scrollTo',
        };
    }

    scrollTo() {
        const screenHeight = $(window).height();

        if (window.innerWidth > 1700) {
            $('html, body').animate(
                {
                    scrollTop: screenHeight - 400,
                },
                500,
            );
        } else {
            $('html, body').animate(
                {
                    scrollTop: screenHeight - 50,
                },
                500,
            );
        }
    }
}

export default ScrolltoView;
