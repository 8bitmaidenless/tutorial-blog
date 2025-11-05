from pathlib import Path

import django
from django import forms, template
from django.forms import BoundField
from django.template.loader import get_template
from django.utils.safestring import mark_safe
from django.conf import settings


COLUMN_COUNT = 3

register = template.Library()


@register.filter
def bulmaform(element):
    classes = {
        'label': '',
        'value': '',
        'single_value': '',
    }
    return render_form(element, classes)


@register.filter
def bulmaform_inline(element):
    classes = {
        'label': 'sr-only',
        'value': '',
        'single_value': '',
    }
    return render_form(element, classes)


@register.filter
def bulmaform_horizontal(element, label_cols='is-2'):
    classes = {
        'label': label_cols,
        'value': '',
        'single_value': '',
    }
    for cl in label_cols.split(' '):
        splitted_class = cl.split('-')
        try:
            value_nb_cols = int(splitted_class[-1])
        except ValueError:
            value_nb_cols = COLUMN_COUNT
        if value_nb_cols >= COLUMN_COUNT:
            splitted_class[-1] = str(COLUMNT_COUNT)
        else:
            offset_class = cl.split('-')
            offset_class[-1] = f'offset-{value_nb_cols}'
            splitted_class[-1] = str(COLUMN_COUNT - value_nb_cols)
            classes['single_value'] += f' {"-".join(offset_class)}'
            classes['single_value'] += f' {"-".join(splitted_class)}'
        classes['value'] += f' {"-".join(splitted_class)}'
    return render_form(element, classes)


@register.filter
def add_field_classes(field):
    if not any((
        is_checkbox(field),
        is_multiple_checkbox(field),
        is_radio(field),
        is_file(field)
    )):
        field_classes = field.field.widget.attrs.get('class', '')
        field_classes += ' control'
        field.field.widget.attrs['class'] = field_classes


def render_form(element, classes):
    if isinstance(element, BoundField):
        add_field_classes(element)
        template = get_template('frontend/forms/field.html')
        context = {
            'field': element,
            'classes': classes,
            'form': element.form,
        }
    else:
        has_management = getattr(element, 'management_form', None)
        if has_management:
            for form in element.forms:
                for field in form.visible_fields():
                    add_field_classes(field)
            template = get_template('frontend/forms/formset.html')
            context = {
                'formset': element,
                'classes': classes,
            }
        else:
            for field in element.visible_fields():
                add_field_classes(field)
            template = get_template('frontend/forms/form.html')
            context = {
                'form': element,
                'classes': classes,
            }
    return template.render(context)


@register.filter
def is_select(field):
    return isinstance(field.field.widget, forms.Select)


@register.filter
def is_multiple_select(field):
    return isinstance(field.field.widget, forms.SelectMultiple)


@register.filter
def is_textarea(field):
    return isinstance(field.field.widget, forms.Textarea)


@register.filter
def is_input(field):
    return isinstance(
        field.field.widget,
        (
            forms.TextInput,
            forms.NumberInput,
            forms.EmailInput,
            forms.PasswordInput,
            forms.URLInput
        )
    )


@register.filter
def is_checkbox(field):
    return isinstance(field.field.widget, forms.CheckboxInput)


@register.filter
def is_multiple_checkbox(field):
    return isinstance(field.field.widget, forms.CheckboxSelectMultiple)


@register.filter
def is_radio(field):
    if django.__version__ >= '4.0':
        return isinstance(field.field.widget, forms.RadioSelect) and not is_multiple_checkbox(field)
    else:
        return isinstance(field.field.widget, forms.RadioSelect)
    

@register.filter
def is_file(field):
    return isinstance(field.field.widget, forms.FileInput)


@register.filter
def addclass(field, css_class):
    if len(field.errors) > 0:
        css_class += ' is-danger'
    field_classes = field.field.widget.attrs.get('class', '')
    field_classes += f' {css_class}'
    return field.as_widget(attrs={'class': field_classes})


@register.filter
def bulma_message_tag(tag):
    return {
        'error': 'danger'
    }.get(tag, tag)


@register.simple_tag
def theme_static():
    try:
        env_path = settings.BULMA_ENV_PATH
        env_path = Path(env_path)
        if not env_path.exists():
            raise FileNotFoundError()
    except:
        return ''
    with open(env_path, 'r') as file:
        current = file.read().strip().lower()
    theme_static = f'{settings.STATIC_URL}css/{current}.min.css'
    return mark_safe(theme_static)