from django.contrib import admin
from .models import Student,Teacher,Contractor,ExamCenter,Candidate,Product,DiscountedProduct
# Register your models here.
@admin.register(Student)
class SrudentAdmin(admin.ModelAdmin):
    list_display=['name','age','fees']

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display=['name','age','salary']

@admin.register(Contractor)
class ContractorAdmin(admin.ModelAdmin):
    list_display=['name','age','payment']

@admin.register(ExamCenter)
class ExamCenterAdmin(admin.ModelAdmin):
    list_display=['center_name','center_city']

@admin.register(Candidate)
class CandidateAdmin(admin.ModelAdmin):
    list_display=['center_name','name','roll_number']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display=['product_name','product_price','stock']

@admin.register(DiscountedProduct)
class DiscountedProductAdmin(admin.ModelAdmin):
    list_display=['product_name','product_price','stock']   
  
