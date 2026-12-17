/* eslint-disable import/prefer-default-export */

const handleUpload = (upload) => {
    const input = upload.querySelector('[data-input]');
    const filename = input.value;

    if (!filename) return;

    const uploadText = upload.querySelector('[data-file]');
    uploadText.classList.add('c-upload__file--selected');
    const splitfilename = filename.split(/(\\|\/)/g).pop();
    uploadText.innerHTML = splitfilename;
};

const handleClick = (upload) => {
    const input = upload.querySelector('[data-input]');

    input.click();
};

export function customUpload() {
    const uploads = [...document.querySelectorAll('[data-component="upload"]')];

    if (!uploads) return;

    uploads.forEach((upload) => {
        const field = upload.querySelector('[data-field]');
        const input = upload.querySelector('[data-input]');

        if (input.value) {
            handleUpload(upload, input);
        }

        field.addEventListener('click', () => handleClick(upload));

        input.addEventListener('change', () => handleUpload(upload));
    });
}
