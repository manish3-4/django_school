from django import forms

class userInput(forms.Form):
    name = forms.CharField
    last = forms.CharField
    phone = forms.IntegerField
    email = forms.EmailField