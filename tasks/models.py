from django.db import models

class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.CharField(unique=True)

# Create your models here.
class Task(models.Model):
    # one to many relashiionship
    project = models.ForeignKey("Project",on_delete=models.CASCADE, default=1) 

    # many to many relationship
    assigned_to = models.ManyToManyField(Employee)

    title = models.CharField(max_length=250)
    description = models.TextField()
    due_date = models.DateField()
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


#Relationship
#One to One
#Many to One
#Many to Many

class TaskDetail(models.Model):
    HIGH = 'H'
    MEDIUM = 'M'
    LOW = 'L'
    PRIORITY_OPTIONS = (
        (HIGH,'High'),
        (MEDIUM,'Medium'),
        (LOW, 'Low')
    )
    
    task = models.OneToOneField(
        Task, 
        on_delete=models.CASCADE,
        # related_name='details' #we can rename the table name
        )
    assigned_to = models.CharField(max_length=100)
    priority = models.CharField(
        max_length=1, choices=PRIORITY_OPTIONS, default= LOW
    )

#Task.objects.get(id=1)
#select * from task where id=2
#ORM = Object Relational Maping

#Task.objects.create()

class Project(models.Model):
    name = models.CharField(100)
    start_date = models.DateField()