from django.db.models.signals import post_save, pre_save, post_delete, pre_delete, post_migrate, pre_migrate, post_init, pre_init
from django.dispatch import receiver
from .models import MyUser

@receiver(post_save, sender=MyUser)
def createDuplicate(sender,instance, created, **kwargs):
    if created:
        print("post save is called")


@receiver(pre_save, sender=MyUser)
def createDuplicate(sender,instance, **kwargs):
    print("pre save is called")


@receiver(post_delete, sender=MyUser)
def postDeleteSignal(sender, **kwargs):
        print("post delete")

@receiver(pre_delete, sender=MyUser)
def preDeleteSignal(sender, **kwargs):
        print("pre delete")

@receiver(post_migrate)
def postMigrate(sender, **kwargs):
      print("migrate is running")


@receiver(pre_migrate)
def preMigrate(sender, **kwargs):
      print("pre migrate is running")

@receiver(pre_init, sender=MyUser)
def preInit(sender, **kwargs):
      print("pre_init")
@receiver(post_init, sender=MyUser)
def postInit(sender, **kwargs):
      print("post_init")