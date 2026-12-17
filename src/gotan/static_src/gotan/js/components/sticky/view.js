import stickybits from 'stickybits';
import { AbstractView } from 'abstracts';

class StickyView extends AbstractView {
    ui() {
        return {
            stickyBit: '[data-sticky-bit]',
            stickyBitContainer: '[data-sticky-container]',
        };
    }

    initialize() {
        stickybits(
            this.ui().stickyBit,
            { useStickyClasses: true },
        );
    }
}

export default StickyView;
