from django.db import models
from django.contrib.auth.models import User

# Event Model
class Event(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    date = models.DateTimeField()
    max_attendees = models.IntegerField()

    def __str__(self):
        return self.title

    def registration_count(self):
        """Returns the count of approved registrations"""
        return self.registration_set.filter(approved=True).count()

# Registration Model
class Registration(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    approved = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.username} - {self.event.title}"

    class Meta:
        unique_together = ('user', 'event')  
