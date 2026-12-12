from django import forms


class ProductForm(forms.Form):
    size = forms.IntegerField(min_value=0)
    name = forms.CharField()
    price = forms.IntegerField(min_value=0)
    release_date = forms.DateField()
    minimal_requirements = forms.JSONField()


# class ProductModelForm(forms.ModelForm):
#     class Meta:
#         model = Product
#         fields = (
#             "size",
#             "name",
#             "price",
#             "release_date",
#             "minimal_requirements",
#             "image",
#             "category",
#         )
