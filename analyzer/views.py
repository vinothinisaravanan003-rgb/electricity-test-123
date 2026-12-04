
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django import forms
from io import BytesIO
from reportlab.pdfgen import canvas

from .forms import ApplianceForm, RegisterForm, MonthlyUsageForm
from .models import Appliance, MonthlyUsage, ActivityLog

from ml_model.prediction import predict_electricity_usage

import csv

from django.core.paginator import Paginator

from openpyxl import Workbook
from django.http import HttpResponse


@login_required
def appliance_list(request):

    if request.method == 'POST':

        form = ApplianceForm(request.POST)

        if form.is_valid():

            appliance = form.save(commit=False)

            appliance.user = request.user

            appliance.daily_energy_consumption = (
                appliance.power_rating
                * appliance.hours_used_per_day
            ) / 1000

            appliance.save()

            ActivityLog.objects.create(
                user=request.user,
                action='Added',
                appliance_name=appliance.name
            )

            return redirect('appliance_list')

    else:
        form = ApplianceForm()

    appliances = Appliance.objects.filter(user=request.user)

    total_monthly_units = 0

    for appliance in appliances:

        if appliance.daily_energy_consumption is None:

            appliance.daily_energy_consumption = (
                appliance.power_rating
                * appliance.hours_used_per_day
            ) / 1000

            appliance.save()

        appliance.monthly_energy_consumption = (
            appliance.daily_energy_consumption * 30
        )

        total_monthly_units += appliance.monthly_energy_consumption

    chart_labels = []
    chart_values = []

    for appliance in appliances:

        chart_labels.append(appliance.name)

        chart_values.append(
            appliance.monthly_energy_consumption
        )

    if total_monthly_units <= 100:
        estimated_bill = 0

    elif total_monthly_units <= 200:
        estimated_bill = (total_monthly_units - 100) * 2.25

    elif total_monthly_units <= 500:
        estimated_bill = (
            100 * 2.25
            + (total_monthly_units - 200) * 4.50
        )

    else:
        estimated_bill = (
            100 * 2.25
            + 300 * 4.50
            + (total_monthly_units - 500) * 6
        )
    recent_activities = ActivityLog.objects.filter(
        user=request.user
    ).order_by('-created_at')[:5]
    return render(request, 'analyzer/appliance_list.html', {
        'appliances': appliances,
        'form': form,
        'total_monthly_units': total_monthly_units,
        'estimated_bill': estimated_bill,
        'chart_labels': chart_labels,
        'chart_values': chart_values,
        'recent_activities': recent_activities
    })
 
@login_required
def edit_appliance(request, id):

    appliance = get_object_or_404(
        Appliance,
        id=id,
        user=request.user
    )

    if request.method == 'POST':

        form = ApplianceForm(request.POST, instance=appliance)

        if form.is_valid():

            appliance = form.save(commit=False)

            appliance.daily_energy_consumption = (
                appliance.power_rating
                * appliance.hours_used_per_day
            ) / 1000

            appliance.save()

            ActivityLog.objects.create(
                user=request.user,
                action='Edited',
                appliance_name=appliance.name
            )

            return redirect('appliance_list')

    else:
        form = ApplianceForm(instance=appliance)

    return render(request, 'analyzer/edit_appliance.html', {
        'form': form,
        'appliance': appliance
    })



@login_required
def delete_appliance(request, id):

    appliance = get_object_or_404(
        Appliance,
        id=id,
        user=request.user
    )

    if request.method == 'POST':
        ActivityLog.objects.create(
            user=request.user,
            action='Deleted',
            appliance_name=appliance.name
        )
        appliance.delete()
        return redirect('appliance_list')

    return render(request, 'analyzer/delete_appliance.html', {
        'appliance': appliance
    })
@login_required
def monthly_report(request):

    appliances = Appliance.objects.filter(user=request.user)

    total_monthly_units = 0

    for appliance in appliances:

        if appliance.daily_energy_consumption is None:

            appliance.daily_energy_consumption = (
                appliance.power_rating *
                appliance.hours_used_per_day
            ) / 1000

            appliance.save()

        appliance.monthly_energy_consumption = (
            appliance.daily_energy_consumption * 30
        )

        total_monthly_units += appliance.monthly_energy_consumption

    if total_monthly_units <= 100:
        estimated_bill = 0

    elif total_monthly_units <= 200:
        estimated_bill = (total_monthly_units - 100) * 2.25

    elif total_monthly_units <= 500:
        estimated_bill = (
            100 * 2.25 +
            (total_monthly_units - 200) * 4.50
        )

    else:
        estimated_bill = (
            100 * 2.25 +
            300 * 4.50 +
            (total_monthly_units - 500) * 6
        )

    return render(request, 'analyzer/monthly_report.html', {
        'appliances': appliances,
        'total_monthly_units': total_monthly_units,
        'estimated_bill': estimated_bill,
        'total_appliances': appliances.count()
    })

@login_required
def download_monthly_pdf(request):

    appliances = Appliance.objects.filter(user=request.user)

    total_monthly_units = 0

    for appliance in appliances:

        if appliance.daily_energy_consumption is None:

            appliance.daily_energy_consumption = (
                appliance.power_rating *
                appliance.hours_used_per_day
            ) / 1000

            appliance.save()

        appliance.monthly_energy_consumption = (
            appliance.daily_energy_consumption * 30
        )

        total_monthly_units += appliance.monthly_energy_consumption

    if total_monthly_units <= 100:
        estimated_bill = 0

    elif total_monthly_units <= 200:
        estimated_bill = (total_monthly_units - 100) * 2.25

    elif total_monthly_units <= 500:
        estimated_bill = (
            100 * 2.25 +
            (total_monthly_units - 200) * 4.50
        )

    else:
        estimated_bill = (
            100 * 2.25 +
            300 * 4.50 +
            (total_monthly_units - 500) * 6
        )

    buffer = BytesIO()

    pdf = canvas.Canvas(buffer)

    pdf.setTitle("Monthly Electricity Report")

    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(50, 800, "Monthly Electricity Report")

    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(50, 760, "Report Summary")

    pdf.setFont("Helvetica", 11)

    pdf.drawString(
        50, 735,
        f"User: {request.user.username}"
    )

    pdf.drawString(
        50, 715,
        f"Total Appliances: {appliances.count()}"
    )

    pdf.drawString(
        50, 695,
        f"Total Monthly Consumption: {total_monthly_units:.2f} kWh"
    )

    pdf.drawString(
        50, 675,
        f"Estimated Bill: Rs. {estimated_bill:.2f}"
    )

    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(50, 635, "Appliance Details")

    y = 605

    pdf.setFont("Helvetica", 10)

    for appliance in appliances:

        pdf.drawString(50, y, f"Appliance: {appliance.name}")

        pdf.drawString(
            50, y - 18,
            f"Power: {appliance.power_rating} Watts"
        )

        pdf.drawString(
            50, y - 36,
            f"Monthly Usage: {appliance.monthly_energy_consumption:.2f} kWh"
        )

        y -= 65

        if y < 80:
            pdf.showPage()
            y = 800
            pdf.setFont("Helvetica", 10)

    pdf.save()

    buffer.seek(0)

    response = HttpResponse(
        buffer.getvalue(),
        content_type='application/pdf'
    )

    response['Content-Disposition'] = (
        'attachment; filename="monthly_electricity_report.pdf"'
    )

    return response

    
def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('appliance_list')
    else:
        form = RegisterForm()
    return render(request, 'analyzer/register.html', {
        'form': form
    })

@login_required
def record_monthly_usage(request):

    form = MonthlyUsageForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():

        appliances = Appliance.objects.filter(user=request.user)

        if not appliances.exists():
            return render(request, 'analyzer/monthly_usage.html', {
                'form': form,
                'error': 'Please add at least one appliance first.'
            })

        total_units = sum(
            (appliance.power_rating *
             appliance.hours_used_per_day * 30) / 1000
            for appliance in appliances
        )

        MonthlyUsage.objects.update_or_create(
            user=request.user,
            year=form.cleaned_data['year'],
            month=form.cleaned_data['month'],
            defaults={
                'total_units': round(total_units, 2)
            }
        )

        return redirect('monthly_report')

    return render(
        request,
        'analyzer/monthly_usage.html',
        {'form': form}
    )

@login_required
def predict_usage(request):

    monthly_records = MonthlyUsage.objects.filter(
        user=request.user
    ).order_by('year', 'month')

    usage_values = [
        record.total_units
        for record in monthly_records
    ]

    is_demo = False

    if len(usage_values) < 3:

        usage_values = [120, 135, 150]
        is_demo = True

    prediction = predict_electricity_usage(usage_values)

    if is_demo:
        chart_labels = ['Month 1', 'Month 2', 'Month 3']
        chart_values = usage_values
    else:
        chart_labels = [
            f"{record.month}/{record.year}"
            for record in monthly_records
        ]
        chart_values = usage_values

    return render(
        request,
        'analyzer/prediction.html',
        {
                    
            'prediction': prediction,
            'records': monthly_records,
            'is_demo': is_demo,
            'chart_labels': chart_labels,
            'chart_values': chart_values
        
        }
    )


@login_required
def database_view(request):

    appliances = Appliance.objects.filter(
        user=request.user
    ).order_by('id')

    monthly_records = MonthlyUsage.objects.filter(
        user=request.user
    ).order_by('-year', '-month', '-id')

    # Appliance search
    appliance_search = request.GET.get('appliance', '')

    if appliance_search:
        appliances = appliances.filter(
            name__icontains=appliance_search
        )

    # Appliance sorting
    sort_by = request.GET.get('sort', '')

    if sort_by == 'name':
        appliances = appliances.order_by('name')
    elif sort_by == 'name_desc':
        appliances = appliances.order_by('-name')
    elif sort_by == 'power':
        appliances = appliances.order_by('power_rating')
    elif sort_by == 'power_desc':
        appliances = appliances.order_by('-power_rating')
    elif sort_by == 'daily':
        appliances = appliances.order_by('daily_energy_consumption')
    elif sort_by == 'daily_desc':
        appliances = appliances.order_by('-daily_energy_consumption')

    # Monthly usage filters
    year = request.GET.get('year', '')
    month = request.GET.get('month', '')

    if year:
        monthly_records = monthly_records.filter(year=year)

    if month:
        monthly_records = monthly_records.filter(month=month)

    # Monthly Records Sorting
    monthly_sort = request.GET.get('monthly_sort', '')

    if monthly_sort == 'year_new':
        monthly_records = monthly_records.order_by('-year', '-month')
    elif monthly_sort == 'year_old':
        monthly_records = monthly_records.order_by('year', 'month')
    elif monthly_sort == 'units_high':
        monthly_records = monthly_records.order_by('-total_units')
    elif monthly_sort == 'units_low':
        monthly_records = monthly_records.order_by('total_units')

    # Appliance Pagination - 10 records per page
    appliance_paginator = Paginator(appliances, 10)
    appliance_page = appliance_paginator.get_page(
        request.GET.get('appliance_page')
    )

    # Monthly Usage Pagination - 10 records per page
    monthly_paginator = Paginator(monthly_records, 10)
    monthly_page = monthly_paginator.get_page(
        request.GET.get('monthly_page')
    )

    return render(
        request,
        'analyzer/database.html',
        {
            'appliances': appliance_page,
            'monthly_records': monthly_page,
            'appliance_search': appliance_search,
            'selected_year': year,
            'selected_month': month,
            'sort_by': sort_by,
            'monthly_sort': monthly_sort,
        }
    )

@login_required
def export_database_csv(request, record_type):

    response = HttpResponse(
        content_type='text/csv'
    )

    if record_type == 'appliances':

        response['Content-Disposition'] = (
            'attachment; filename="appliance_records.csv"'
        )

        writer = csv.writer(response)

        writer.writerow([
            'ID',
            'Appliance Name',
            'Power Rating (W)',
            'Hours Per Day',
            'Daily Energy (kWh)',
            'Created At'
        ])

        appliances = Appliance.objects.filter(
            user=request.user
        )

        search = request.GET.get('appliance', '')

        if search:
            appliances = appliances.filter(
                name__icontains=search
            )

        for appliance in appliances:
            writer.writerow([
                appliance.id,
                appliance.name,
                appliance.power_rating,
                appliance.hours_used_per_day,
                appliance.daily_energy_consumption,
                appliance.created_at
            ])

    elif record_type == 'monthly':

        response['Content-Disposition'] = (
            'attachment; filename="monthly_usage_records.csv"'
        )

        writer = csv.writer(response)

        writer.writerow([
            'ID',
            'Year',
            'Month',
            'Total Units (kWh)',
            'Recorded At'
        ])

        records = MonthlyUsage.objects.filter(
            user=request.user
        )

        year = request.GET.get('year', '')
        month = request.GET.get('month', '')

        if year:
            records = records.filter(year=year)

        if month:
            records = records.filter(month=month)

        for record in records:
            writer.writerow([
                record.id,
                record.year,
                record.month,
                record.total_units,
                record.recorded_at
            ])

    else:
        return HttpResponse('Invalid export type')

    return response


@login_required
def export_database_excel(request, record_type):

    workbook = Workbook()
    sheet = workbook.active

    if record_type == 'appliances':

        sheet.title = "Appliance Records"

        sheet.append([
            'ID',
            'Appliance Name',
            'Power Rating (W)',
            'Hours Per Day',
            'Daily Energy (kWh)',
            'Created At'
        ])

        appliances = Appliance.objects.filter(user=request.user)

        for appliance in appliances:
            sheet.append([
                appliance.id,
                appliance.name,
                appliance.power_rating,
                appliance.hours_used_per_day,
                appliance.daily_energy_consumption,
                str(appliance.created_at)
            ])

        filename = "appliance_records.xlsx"

    elif record_type == 'monthly':

        sheet.title = "Monthly Usage"

        sheet.append([
            'ID',
            'Year',
            'Month',
            'Total Units (kWh)',
            'Recorded At'
        ])

        records = MonthlyUsage.objects.filter(user=request.user)

        for record in records:
            sheet.append([
                record.id,
                record.year,
                record.month,
                record.total_units,
                str(record.recorded_at)
            ])

        filename = "monthly_usage_records.xlsx"

    else:
        return HttpResponse("Invalid export type")

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )

    response['Content-Disposition'] = f'attachment; filename="{filename}"'

    workbook.save(response)

    return response

