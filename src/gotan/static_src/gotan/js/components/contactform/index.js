import { AbstractComponent } from 'abstracts';
import ContactFormView from 'components/contactform/view';

class ContactFormComponent extends AbstractComponent {
    get loadViews() {
        return [ContactFormView];
    }
}

export default ContactFormComponent;
