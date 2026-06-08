document.addEventListener('DOMContentLoaded', () => {
    const dropdown = document.getElementById('iconDropdown');
    if (dropdown) {
        const trigger = dropdown.querySelector('.dropdown-trigger button');
        const previewIcon = document.getElementById('selectedIconPreview').querySelector('i');
        const previewLabel = document.getElementById('selectedIconLabel');
        const options = dropdown.querySelectorAll('.icon-option');

        trigger.addEventListener('click', (e) => {
            e.preventDefault();
            dropdown.classList.toggle('is-active');
        });

        document.addEventListener('click', (e) => {
            if (!dropdown.contains(e.target)) {
                dropdown.classList.remove('is-active');
            }
        });

        options.forEach(option => {
            const radio = option.querySelector('input[type="radio"]');
            const iconClass = option.querySelector('i').className;
            const labelText = option.querySelector('span:last-child').textContent;

            if (radio.checked) {
                previewIcon.className = iconClass;
                previewLabel.textContent = labelText;
            }

            option.addEventListener('click', () => {
                previewIcon.className = iconClass;
                previewLabel.textContent = labelText;
                dropdown.classList.remove('is-active');
            });
        });
    }

    document.querySelectorAll('.delete').forEach(btn => {
        btn.addEventListener('click', function () {
            this.parentElement.style.display = 'none';
        });
    });
});
