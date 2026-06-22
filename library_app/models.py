# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class Author(models.Model):
    code = models.AutoField(primary_key=True)
    lastname = models.CharField(max_length=255)
    firstname = models.CharField(max_length=255)
    middlename = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'author'


class Book(models.Model):
    code = models.AutoField(primary_key=True)
    title = models.CharField(max_length=255)

    class Meta:
        managed = True
        db_table = 'book'


class Bookauthor(models.Model):
    code = models.AutoField(primary_key=True)
    authorcode = models.ForeignKey(Author, models.CASCADE, db_column='authorcode')
    bookcode = models.ForeignKey(Book, models.CASCADE, db_column='bookcode')

    class Meta:
        managed = True
        db_table = 'bookauthor'


class Copy(models.Model):
    STATUS_CHOICES = [
        ('available', 'Доступна'),
        ('issued', 'Выдана'),
        ('repair', 'На ремонте'),
        ('lost', 'Утеряна'),
    ]
    code = models.AutoField(primary_key=True)
    inventorynumber = models.CharField(max_length=50)
    editioncode = models.ForeignKey('Edition', models.CASCADE, db_column='editioncode')
    status = models.CharField(max_length=50, blank=True, null=True)

#для того, чтобы на странице при добавлении выдачи отображалось нормальное название
    def __str__(self):
        book_title = self.editioncode.bookcode.title if self.editioncode else "Неизвестная книга"
        return f"{self.inventorynumber} - {book_title}"

    class Meta:
        managed = True
        db_table = 'copy'


class Edition(models.Model):
    code = models.AutoField(primary_key=True)
    bookcode = models.ForeignKey(Book, models.CASCADE, db_column='bookcode')
    yearpublished = models.IntegerField(blank=True, null=True)
    publishercode = models.ForeignKey('Publisher', models.CASCADE, db_column='publishercode')

    class Meta:
        managed = True
        db_table = 'edition'


class Employee(models.Model):
    code = models.AutoField(primary_key=True)
    address = models.CharField(max_length=255, blank=True, null=True)
    phone = models.CharField(max_length=50, blank=True, null=True)
    positioncode = models.ForeignKey('Position', models.CASCADE, db_column='positioncode')
    lastname = models.CharField(max_length=255, blank=True, null=True)
    firstname = models.CharField(max_length=255, blank=True, null=True)
    middlename = models.CharField(max_length=255, blank=True, null=True)

#нормальное имя для сотрудников при выводе
    def __str__(self):
        return f"{self.lastname} {self.firstname} {self.middlename or ''}".strip()

    class Meta:
        managed = True
        db_table = 'employee'


class Issue(models.Model):
    code = models.AutoField(primary_key=True)
    readercode = models.ForeignKey('Reader', models.CASCADE, db_column='readercode')
    copycode = models.ForeignKey(Copy, models.CASCADE, db_column='copycode')
    issuedate = models.DateField()
    returndate = models.DateField(blank=True, null=True)
    employeecode = models.ForeignKey(Employee, models.CASCADE, db_column='employeecode')

    class Meta:
        managed = True
        db_table = 'issue'


class Position(models.Model):
    code = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)

    class Meta:
        managed = True
        db_table = 'position'


class Publisher(models.Model):
    code = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    address = models.TextField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'publisher'


class Reader(models.Model):
    code = models.AutoField(primary_key=True)
    ticketnumber = models.CharField(unique=True, max_length=50)
    fullname = models.CharField(max_length=255)
    birthdate = models.DateField(blank=True, null=True)
    address = models.CharField(max_length=255, blank=True, null=True)
    phone = models.CharField(max_length=50, blank=True, null=True)

#имя с билетом
    def __str__(self):
        return f"{self.fullname} (билет №{self.ticketnumber})"

    class Meta:
        managed = True
        db_table = 'reader'
