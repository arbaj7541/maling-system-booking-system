from django import forms


class ContactForm(forms.Form):
    full_name=forms.CharField(required=True)
    Mob=forms.IntegerField(required=True)
    Email=forms.EmailField(required=True)
    message= forms.CharField(widget=forms.Textarea,required=True)
    
    