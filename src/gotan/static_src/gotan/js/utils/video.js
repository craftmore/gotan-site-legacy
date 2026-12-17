import { YOUTUBE_READY } from 'constants';
import { Radio } from 'utils/radio';

class Video {
    constructor() {
        global.onYouTubeIframeAPIReady = this._triggerYoutubeCallback.bind(this);
    }

    _triggerYoutubeCallback() {
        Radio.viewport.trigger(YOUTUBE_READY);
    }
}

export default Video;
