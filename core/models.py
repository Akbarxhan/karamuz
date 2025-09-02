
from django.db import models
from django.db.models import ForeignKey
from django.utils.text import slugify


# Create your models here.
# Python code lari va class lari (orm) asosida baza yaratib beradi
# ORM -> Object Relational Mapping




class Category(models.Model):
    name = models.CharField(max_length=128)
    slug = models.SlugField(max_length=128, null=True, blank=True)
    is_menu = models.BooleanField()

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        return super(Category,self).save(*args,**kwargs)

    def __str__(self):
        return f"{self.name} | {self.slug} | {self.is_menu}"

    class Meta:
        verbose_name = 'Category'
        verbose_name_plural = '1.Categories'

class News(models.Model):
    title = models.CharField(max_length=512)
    short = models.TextField()
    desc1 = models.TextField()
    img1 = models.ImageField(upload_to='news/')
    img2 = models.ImageField(upload_to='news/',null=True,blank=True)
    date = models.DateTimeField(auto_now_add=True,auto_now=False)
    ctg = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True,blank=True)
    tag = models.CharField(max_length=512)
    view = models.IntegerField(default=0,editable=False)

    def save(self,*args,**kwargs):
        if '#' not in self.tag:
            self.tag = "#" + " #".join(self.tag.lower().split()).strip()

        return super(News,self).save(*args,**kwargs)


    def get_tag(self):
        return self.tag.strip('#').split('#')



    def __str__(self):
        return f"{' '.join(self.title.split()[:2])}"


    class Meta:
        verbose_name = 'New'
        verbose_name_plural = '2.News'

class Subscription(models.Model):
    email = models.EmailField()
    is_trash =models.BooleanField(default=False)

    def __str__(self):
        return f"{self.email} - {self.is_trash}"


     # class Meta:
     #    verbose_name = 'Subscription'
     #    verbose_name_plural = '2.Subscriptions'


class Comment(models.Model):
    user = models.CharField(max_length=56)
    text = models.TextField()
    date = models.DateTimeField(auto_now_add=True)
    new = ForeignKey(News, on_delete = models.CASCADE, null= True, blank = True)

    def __str__(self):
        return  f"{self.user} - {self.text}"

    class Meta:
        verbose_name = 'Comment'
        verbose_name_plural = '3.Comments'