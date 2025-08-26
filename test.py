from plyer import notification

notification.notify(
    title="Test Notification",
    message="If you see this, Plyer works!",
    timeout=5
)

input("Press Enter after checking the notification...")
