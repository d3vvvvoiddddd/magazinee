// Автоматическое скрытие всплывающих уведомлений через 4 секунды
document.addEventListener("DOMContentLoaded", function() {
    const alerts = document.querySelectorAll(".message-alert");
    alerts.forEach(function(alert) {
        setTimeout(function() {
            alert.style.transition = "opacity 0.6s ease, transform 0.6s ease";
            alert.style.opacity = "0";
            alert.style.transform = "translateX(100px)";
            setTimeout(function() {
                alert.remove();
            }, 600);
        }, 4000);
    });
});
