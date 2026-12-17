import { AbstractComponent } from 'abstracts';
import VideoView from 'components/video/view';

class VideoComponent extends AbstractComponent {
    get loadViews() {
        return [VideoView];
    }
}

export default VideoComponent;
