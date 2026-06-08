document.addEventListener('DOMContentLoaded', () => {
    const $navbarBurgers = Array.prototype.slice.call(document.querySelectorAll('.navbar-burger'), 0);
    if ($navbarBurgers.length > 0) {
        $navbarBurgers.forEach(el => {
            el.addEventListener('click', () => {
                const target = el.dataset.target;
                const $target = document.getElementById(target);
                el.classList.toggle('is-active');
                $target.classList.toggle('is-active');
            });
        });
    }

    const userDropdown = document.getElementById('userDropdown');
    const userDropdownLink = document.getElementById('userDropdownLink');

    if (userDropdown && userDropdownLink) {
        userDropdownLink.addEventListener('click', (e) => {
            e.stopPropagation();
            userDropdown.classList.toggle('is-active');
        });
    }

    document.addEventListener('click', (e) => {
        if (userDropdown && !userDropdown.contains(e.target)) {
            userDropdown.classList.remove('is-active');
        }
    });
});

function handleDelete(e) {
    e.preventDefault();
    const taskId = this.id;

    Swal.fire({
        title: 'Hapus Task?',
        text: 'Apakah Anda yakin ingin menghapus task ini? Tindakan ini tidak dapat dibatalkan.',
        icon: 'warning',
        showCancelButton: true,
        confirmButtonColor: '#f14668',
        cancelButtonColor: '#7a7a7a',
        confirmButtonText: 'Ya, Hapus!',
        cancelButtonText: 'Batal'
    }).then((result) => {
        if (result.isConfirmed) {
            const form = document.getElementById('deleteForm');
            form.action = `/${taskId}/delete`;
            form.submit();
        }
    });
}

document.querySelectorAll('.delete-btn').forEach(btn => {
    btn.addEventListener('click', handleDelete);
    btn.setAttribute('data-listener-attached', 'true');
});

const infiniteScrollTrigger = document.getElementById('infinite-scroll-trigger');
const taskListBody = document.getElementById('task-list-body');
let currentPage = 1;
let isLoading = false;
let hasMoreData = true;

if (infiniteScrollTrigger && window.innerWidth <= 768) {
    const observer = new IntersectionObserver((entries) => {
        if (entries[0].isIntersecting && !isLoading && hasMoreData) {
            loadMoreTasks();
        }
    }, { rootMargin: "100px" });

    observer.observe(infiniteScrollTrigger);

    async function loadMoreTasks() {
        isLoading = true;
        currentPage++;
        const urlParams = new URLSearchParams(window.location.search);
        urlParams.set('page', currentPage);
        urlParams.set('ajax', '1');

        try {
            const response = await fetch(`${window.location.pathname}?${urlParams.toString()}`, {
                headers: { 'X-Requested-With': 'XMLHttpRequest' }
            });

            if (!response.ok) throw new Error('Network response was not ok');

            const html = await response.text();

            if (html.trim() === '') {
                hasMoreData = false;
                infiniteScrollTrigger.style.display = 'none';
            } else {
                taskListBody.insertAdjacentHTML('beforeend', html);

                const newDeleteBtns = taskListBody.querySelectorAll('.delete-btn:not([data-listener-attached])');
                newDeleteBtns.forEach(btn => {
                    btn.addEventListener('click', handleDelete);
                    btn.setAttribute('data-listener-attached', 'true');
                });
            }
        } catch (error) {
            console.error('Error fetching more tasks:', error);
            hasMoreData = false;
            infiniteScrollTrigger.style.display = 'none';
        } finally {
            isLoading = false;
        }
    }
}
