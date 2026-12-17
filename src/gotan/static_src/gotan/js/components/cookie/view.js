import Cookies from 'js-cookie';
import { AbstractView } from 'abstracts';

import { COOKIE_NAME, COOKIE_EXPIRATION } from 'components/cookie/config';

class CookieView extends AbstractView {
    events = {
        'click [data-button]': '_onClickClose',
    };

    initialize() {
        const consentGiven = Cookies.get(COOKIE_NAME);

        if (typeof consentGiven === 'undefined') {
            this._showElement();
        } else {
            // Already accepted → load Adform tracking
            this._loadAdformTracking();
        }
    }

    _showElement() {
        this.el.classList.add('c-cookie--show');
    }

    _onClickClose() {
        Cookies.set(COOKIE_NAME, true, { expires: COOKIE_EXPIRATION });
        // User accepted cookies → load Adform
        this._loadAdformTracking();

        this.el.classList.remove('c-cookie--show');
    }

    _loadAdformTracking() {
        // eslint-disable-next-line no-nested-ternary
        window._adftrack = Array.isArray(window._adftrack) ? window._adftrack : (
            window._adftrack ? [window._adftrack] : []
        );

        window._adftrack.push({ pm: 399598 });

        const s = document.createElement('script');
        s.type = 'text/javascript';
        s.async = true;
        s.src = 'https://track.adform.net/serving/scripts/trackpoint/async/';
        const x = document.getElementsByTagName('script')[0];
        x.parentNode.insertBefore(s, x);
    }
}

export default CookieView;
