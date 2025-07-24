from django import forms
from tasks.models import Task
#Django Form
class TaskForm(forms.Form):
    title = forms.CharField(max_length=250)
    description = forms.CharField(widget=forms.Textarea, label="Task Description")
    due_date = forms.DateField(widget=forms.SelectDateWidget, label="Due Date")
    assigned_to = forms.MultipleChoiceField(widget=forms.CheckboxSelectMultiple, choices=[], label='Assigned To')

    def __init__(self, *args, **kwargs):
        print(args, kwargs)
        employee = kwargs.pop("employees", [])
        print(employee)
        super().__init__(*args, **kwargs)
        print(self.fields)
        self.fields['assigned_to'].choices=[(emp.id, emp.name) for emp in employee]




class StyledForMixin:
    default_classes ="w-full border-blue-500  border-2 bg-blue-100"

    def applyed_style_widgets(self):
        for filed_name, field in self.fields.items():
            if isinstance(field.widget, forms.TextInput):
                field.widget.attrs.update({
                    'class' : self.default_classes,
                    'placeholder' : f"enter {field.label.lower()}"
                })
            elif isinstance(field.widget, forms.Textarea):
                field.widget.attrs.update({
                    'class' : self.default_classes,
                    'placeholder' : f"enter {field.label.lower()}"
                })
            elif isinstance(field.widget, forms.CheckboxSelectMultiple):
                field.widget.attrs.update({
                    'class' : "border-blue-500  border-2 bg-blue-100",
                    'placeholder' : f"enter {field.label.lower()}"
                })
            elif isinstance(field.widget, forms.SelectDateWidget):
                field.widget.attrs.update({
                    'class' : "border-blue-500  border-2 bg-blue-100",
                    'placeholder' : f"enter {field.label.lower()}"
                })

#Django Model Form
class TaskModelForm(StyledForMixin,forms.ModelForm):
    class Meta:
        model = Task
        fields = ['tilte', 'description', 'due_date', 'assigned_to']
        widgets ={
            'due_date' : forms.SelectDateWidget,
            'assigned_to' : forms.CheckboxSelectMultiple
        }

        #we can use exclude, when we will have many fields and we do not need some fields, then we can write those some names and others will automatically be added
        '''manual widegts'''
        # widgets ={
        #     'tilte' : forms.TextInput(attrs={
        #         'class' : "w-full border-blue-500  border-2 bg-blue-100",
        #         'placeholder' : "Enter the title"
        #     }),
        #     'description' : forms.Textarea(attrs={
        #         'class' : "w-full mt-2 border-blue-500 border-2 bg-blue-100",
        #         'placeholder' : "Enter the Description"
        #     }),
        #     'due_date': forms.SelectDateWidget(attrs={
        #         'class' : "border-2 border-red-500 bg-blue-200"
        #     }),
        #     'assigned_to': forms.CheckboxSelectMultiple
        # }
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.applyed_style_widgets()