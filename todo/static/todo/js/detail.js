document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('.delete-task-btn').forEach(btn => {
        btn.addEventListener('click', function (e) {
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
        });
    });

    document.querySelectorAll('.delete').forEach(btn => {
        btn.addEventListener('click', function () {
            this.parentElement.style.display = 'none';
        });
    });
});
