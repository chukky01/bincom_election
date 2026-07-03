from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.db.models import Sum
from django.db import transaction
from django.utils import timezone

from .models import LGA, Ward, PollingUnit, AnnouncedPUResult

DELTA_STATE_ID = 25

PARTY_CODES = ['PDP', 'DPP', 'ACN', 'PPA', 'CDC', 'JP', 'ANPP', 'LABO', 'CPP']

#Question 1: single polling unit result
def pu_result_page(request):
    #render page with 3 chained dropdowns(LGA -> WARD -> Polling unit)
    lgas = LGA.objects.filter(state_id=DELTA_STATE_ID).order_by('lga_name')
    return render(request, 'results/pu_result.html',{'lgas': lgas})

def get_wards(request, lga_uniqueid):
    lga = LGA.objects.get(unique=lga_uniqueid)
    #wards are linked by lga_id not lga.uniqueid
    wards = Ward.objects.filter(lga_id=lga.lga_id).order_by('ward_name')
    data = [{'uniqueid': w.uniqueid, 'name': w.ward_name} for w in wards]
    return JsonResponse(data, safe=False)

def get_polling_units(request, ward_uniqueid):
    #Given a ward's uniqueid, return its polling units as JSON
    ward = Ward.objects.get(uniqueid=ward_uniqueid)

    pus = PollingUnit.objects.filter(
        ward_id=ward.ward_id,
        lga_id=ward.lga_id
    ).order_by('polling_unit_name')
    data = [{'unique': p.uniqueid, 'name': str(p)} for p in pus]
    return JsonResponse(data, safe=False)

def get_pu_results(request, pu_uniqueid):
    #given polling unit's uniqueid, return summed score per party for that polling unit
    results = (
        AnnouncedPUResult.objects
        .filter(polling_unit_uniqueid=str(pu_uniqueid))
        .values('party_abbreviation') #group by party
        .annotate(total=Sum('party_score')) #sum the score per group
        .order_by('-total') #highest score first
    )
    return JsonResponse(list(results), safe=False)



# Create your views here.
def lga_summary_page(request):
    """
    Takes every polling unit under that LGA after user picks an LGA, pull all
    their announced_pu_results rows, and sum the scores per party.
    """
    lgas = LGA.objects.filter(state_id=DELTA_STATE_ID).order_by('lga_name')
    selected_lga = None
    results = None

    lga_uniqueid = request.GET.get('lga')
    if lga_uniqueid:
        selected_lga = LGA.objects.get(uniqueid=lga_uniqueid)

        #get every polling unit under this LGA
        pu_uniqueids = PollingUnit.objects.filter(
            lga_id=selected_lga.lga_id
        ).values_list('uniqueid', flat=True)

        #convert each id to a string
        pu_uniqueids_str = [str(pk) for pk in pu_uniqueids]

        results = (
            AnnouncedPUResult.objects
            .filter(polling_unit_uniqueid__in=pu_uniqueids_str)
            .values('party_abbreviation')
            .annotate(total=Sum('party_score'))
            .order_by('-total')
        )
    return render(request, 'results/lga_summary.html', {
        'lgas': lgas,
        'selected_lga': selected_lga,
        'results': results,
    })




def add_pu_result_page(request):
    lgas = LGA.objects.filter(state_id=DELTA_STATE_ID).order_by('lga_name')

    if request.method == 'POST':
        pu_uniqueid = request.POST.get('polling_unit')
        entered_by = request.POST.get('entered_by', '').strip() or 'web_entry'

        # run everything inside this block as one unit.

        with transaction.atomic():
            for party_code in PARTY_CODES:
                score = request.POST.get(f'score_{party_code}')
                if score:  # only insert if the user actually typed a number
                    AnnouncedPUResult.objects.create(
                        polling_unit_uniqueid=pu_uniqueid,
                        party_abbreviation=party_code,
                        party_score=int(score),
                        entered_by_user=entered_by,
                        date_entered=timezone.now(),
                        user_ip_address=request.META.get('REMOTE_ADDR', ''),
                    )

        return redirect('add_pu_result_success')

    return render(request, 'results/add_pu_result.html', {
        'lgas': lgas,
        'parties': PARTY_CODES,
    })


def add_pu_result_success(request):
    return render(request, 'results/add_pu_result_success.html')