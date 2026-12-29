/* ============================================================
   Football 4U — Main JavaScript
   ============================================================ */
document.addEventListener('DOMContentLoaded', function () {
    // Confirm before deleting records in the Admin Panel
    document.querySelectorAll('[data-confirm]').forEach(function (el) {
        el.addEventListener('click', function (e) {
            if (!window.confirm(el.getAttribute('data-confirm'))) {
                e.preventDefault();
            }
        });
    });

    // Highlight the active nav link based on the current path
    var path = window.location.pathname;
    document.querySelectorAll('.f4u-navbar .nav-link').forEach(function (link) {
        if (link.getAttribute('href') === path) {
            link.classList.add('active');
        }
    });
});
