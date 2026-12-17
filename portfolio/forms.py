from django import forms

from .models import ContactMessage


class ContactForm(forms.ModelForm):
    """Server-validated contact form with an invisible honeypot field."""

    website = forms.CharField(required=False, widget=forms.HiddenInput)

    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']

    def clean_website(self) -> str:
        value = self.cleaned_data.get('website', '')
        if value:
            raise forms.ValidationError('Automated submission rejected.')
        return value

    def clean_name(self) -> str:
        name = self.cleaned_data.get('name', '').strip()
        if len(name) < 2:
            raise forms.ValidationError('Enter your name (at least 2 characters).')
        return name

    def clean_subject(self) -> str:
        subject = self.cleaned_data.get('subject', '').strip()
        if len(subject) < 3:
            raise forms.ValidationError('Add a brief subject (at least 3 characters).')
        return subject

    def clean_message(self) -> str:
        message = self.cleaned_data.get('message', '').strip()
        if len(message) < 10:
            raise forms.ValidationError('Message must be at least 10 characters.')
        return message
