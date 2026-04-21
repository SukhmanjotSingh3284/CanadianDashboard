import csv
from io import TextIOWrapper
from django.shortcuts import render, redirect
from django.db.models import Sum, Max
from .forms import CSVUploadForm
from .models import PopulationRecord

def home(request):
    return render(request, 'dashboard/home.html')

def upload_csv(request):
    message = ""
    error = ""

    if request.method == "POST":
        form = CSVUploadForm(request.POST, request.FILES)
        if form.is_valid():
            csv_file = request.FILES["csv_file"]

            if not csv_file.name.endswith('.csv'):
                error = "Please upload a valid CSV file."
                return render(request, 'dashboard/upload.html', {'form': form, 'error': error})

            try:
                decoded_file = TextIOWrapper(csv_file.file, encoding='utf-8')
                reader = csv.DictReader(decoded_file)

                required_columns = ['province', 'year', 'population']
                if not all(column in reader.fieldnames for column in required_columns):
                    error = "CSV must contain province, year, and population columns."
                    return render(request, 'dashboard/upload.html', {'form': form, 'error': error})

                PopulationRecord.objects.all().delete()

                for row in reader:
                    PopulationRecord.objects.create(
                        province=row['province'],
                        year=int(row['year']),
                        population=int(row['population'])
                    )

                return redirect('data_list')

            except Exception as e:
                error = f"Error processing file: {str(e)}"
    else:
        form = CSVUploadForm()

    return render(request, 'dashboard/upload.html', {
        'form': form,
        'message': message,
        'error': error
    })

def data_list(request):
    records = PopulationRecord.objects.all().order_by('province', 'year')
    return render(request, 'dashboard/data_list.html', {'records': records})

def charts_view(request):
    province_data = (
        PopulationRecord.objects.values('province')
        .annotate(total_population=Sum('population'))
        .order_by('province')
    )

    provinces = [item['province'] for item in province_data]
    totals = [item['total_population'] for item in province_data]

    yearly_data = (
        PopulationRecord.objects.values('year')
        .annotate(total_population=Sum('population'))
        .order_by('year')
    )

    years = [item['year'] for item in yearly_data]
    yearly_totals = [item['total_population'] for item in yearly_data]

    latest_year = PopulationRecord.objects.aggregate(Max('year'))['year__max']

    top_provinces = []
    top_values = []

    if latest_year is not None:
        latest_data = (
            PopulationRecord.objects.filter(year=latest_year)
            .values('province', 'population')
            .order_by('-population')[:10]
        )
        top_provinces = [item['province'] for item in latest_data]
        top_values = [item['population'] for item in latest_data]

    context = {
        'provinces': provinces,
        'totals': totals,
        'years': years,
        'yearly_totals': yearly_totals,
        'top_provinces': top_provinces,
        'top_values': top_values,
        'latest_year': latest_year,
    }

    return render(request, 'dashboard/charts.html', context)