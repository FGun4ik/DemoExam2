function confirmDelete(actionUrl, message) {
    const modal = document.getElementById('deleteModal');
    const text  = document.getElementById('deleteModalText');
    const form  = document.getElementById('deleteForm');

    text.textContent = message || 'Вы уверены? Это действие нельзя отменить.';
    form.action = actionUrl;
    modal.classList.add('active');
}

function closeDeleteModal() {
    document.getElementById('deleteModal').classList.remove('active');
}

document.addEventListener('DOMContentLoaded', () => {
    const overlay = document.getElementById('deleteModal');
    if (overlay) {
        overlay.addEventListener('click', function(e) {
            if (e.target === overlay) closeDeleteModal();
        });
    }
});
