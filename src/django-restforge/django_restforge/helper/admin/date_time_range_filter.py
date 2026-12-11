from rangefilter.filters import DateTimeRangeFilter as BaseDateTimeRangeFilter
from django import forms

class DateTimeRangeFilter(BaseDateTimeRangeFilter):
    def get_form(self, request):
        form = super().get_form(request)
        form.fields[self.lookup_kwarg_gte].label = 'From'
        form.fields[self.lookup_kwarg_lte].label = 'To'
        for field in form.fields.values():
              field.widget = forms.SplitDateTimeWidget(
                date_format='%Y-%m-%d',
                time_format='%H:%M',
                date_attrs={
                    'type': 'date',
                    'style': 'display: block; margin-left: 38px; width: 150px; box-sizing: border-box; margin-top:-5px',
                },
                time_attrs={
                    'type': 'time',
                    'style': 'display: block; margin-left: 38px; margin-top: 4px; width: 120px; box-sizing: border-box;',
                },
            )
        return form