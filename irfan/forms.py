from django import forms




class MesssageForm(forms.Form):
    name=forms.CharField(label='name',max_length=30,min_length=3)
    email=forms.EmailField(label='email')
    subject=forms.CharField(max_length=100,label='subject')
    message=forms.CharField(label='message',widget=forms.TextInput)
    
    
    
    