/**
 * Gym Calorie Tracker — Minimal JavaScript
 * Only used where necessary (delete confirmations are in HTML onsubmit).
 */

// Auto-hide success/error alerts after 5 seconds
document.addEventListener("DOMContentLoaded", function () {
    const alerts = document.querySelectorAll(".alert");
    alerts.forEach(function (alert) {
        setTimeout(function () {
            alert.style.transition = "opacity 0.5s";
            alert.style.opacity = "0";
            setTimeout(function () {
                alert.remove();
            }, 500);
        }, 5000);
    });
});
