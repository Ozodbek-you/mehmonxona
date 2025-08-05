from django.db import models


class Room_type(models.Model):
    title = models.CharField(max_length=150)

    def __str__(self):
        return self.title

class Room_size(models.Model):
    title = models.CharField(max_length=150)
    dic = models.TextField()

    def __str__(self):
        return self.title

class Employee(models.Model):
    name = models.CharField(max_length=20)
    surname = models.CharField(max_length=20)
    seria_id = models.CharField(max_length=20)
    address = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['seria_id'], name='unique_employee_seria_id')
        ]

    def __str__(self):
        return self.name

class Rooms(models.Model):
    title = models.CharField(max_length=100)
    id_room_size = models.ForeignKey(Room_size, on_delete=models.CASCADE)
    price = models.IntegerField()
    id_room_type = models.ForeignKey(Room_type, on_delete=models.CASCADE)
    id_employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title


class Users(models.Model):
    name = models.CharField(max_length=20)
    surname = models.CharField(max_length=15)
    seria_id = models.CharField(max_length=20)
    phone = models.CharField(max_length=20)
    is_activ = models.BooleanField(default=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['seria_id'], name='unique_users_seria_id')
        ]

    def __str__(self):
        return self.name

class Deal(models.Model):
    id_user = models.ForeignKey(Users, on_delete=models.CASCADE)
    id_room = models.ForeignKey(Rooms, on_delete=models.CASCADE)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()



