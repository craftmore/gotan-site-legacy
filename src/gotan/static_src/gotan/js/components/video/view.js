import { AbstractView } from 'abstracts';
import { YOUTUBE_READY } from 'constants';
import { Radio } from 'utils/radio';

class VideoView extends AbstractView {
    ui = {
        figure: '[data-overlay]',
    };

    initialize() {
        const { videoUrl } = this.$el.find('[data-video-url]').data();
        const videoRegex = /^.*(?:(?:youtu\.be\/|v\/|vi\/|u\/\w\/|embed\/)|(?:(?:watch)?\?v(?:i)?=|&v(?:i)?=))([^#&?]+).*/;
        this.videoId = videoUrl.match(videoRegex);
        this.listenTo(Radio.viewport, YOUTUBE_READY, this.onYouTubeIframeAPIReady);

        // Load the YOUTUBE API script only once
        if (!document.querySelector('script[src="https://www.youtube.com/iframe_api"]')) {
            const tag = document.createElement('script');
            tag.src = 'https://www.youtube.com/iframe_api';
            const firstScriptTag = document.getElementsByTagName('script')[0];
            firstScriptTag.parentNode.insertBefore(tag, firstScriptTag);
        }
    }

    onYouTubeIframeAPIReady() {
        const [playerElem] = this.$el.find('[data-video-player]');
        const [, videoId] = this.videoId;

        this.player = new global.YT.Player(playerElem, {
            videoId,
            events: {
                onReady: this.onPlayerReady,
            },
        });
    }

    onImageClick = () => {
        this.player.playVideo();
        this.player.setVolume(10);
        this.$el.find(this.ui.figure).fadeOut();
    };

    onPlayerReady = () => {
        this.$el.find(this.ui.figure)[0].onclick = this.onImageClick;
    };
}

export default VideoView;
