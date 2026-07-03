from django.db import models

class State(models.Model):
    #maps to the 'states' table
    state_id = models.IntegerField(primary_key=True)
    state_name = models.CharField(max_length=50)

    class Meta:
        managed = False
        db_table = 'states'

    def __str__(self):
        return self.state_name

class LGA(models.Model):
    #Maps to the 'lga' table
    uniqueid = models.AutoField(primary_key=True)
    lga_id = models.IntegerField()
    lga_name = models.CharField(max_length=50)
    state_id = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'lga'

    def __str__(self):
        return self.lga_name

class Ward(models.Model):
    #maps to the 'ward' table.
    uniqueid = models.AutoField(primary_key=True)
    ward_id = models.CharField(max_length=50)
    lga_id = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'ward'

    def __str__(self):
        return self.ward_name

class PollingUnit(models.Model):
    #maps tp the 'polling_unit' table
    uniqueid = models.AutoField(primary_key=True)
    polling_unit_id = models.IntegerField()
    ward_id = models.IntegerField()
    lga_id = models.IntegerField()
    polling_unit_name = models.CharField(max_length=50, null=True, blank=True)

    class Meta:
        managed = False
        db_table = 'polling_unit'

    def __str__(self):
        return self.polling_unit_name or f'PU {self.polling_unit_id}'

class Party(models.Model):
    #Maps to the 'party' table(list of all 9 political parties)
    id = models.AutoField(primary_key=True)
    partyid = models.CharField(max_length=11)
    partyname = models.CharField(max_length=11)

    class Meta:
        managed = False
        db_table = 'party'

    def __str__(self):
        return self.partyname

class AnnouncedPUResults(models.Model):
    #Maps to 'announced_pu_results'
    result_id = models.AutoField(primary_key=True)

    polling_unit_uniqueid = models.CharField(max_length=50)

    party_abbreviation = models.CharField(max_length=4)
    party_score = models.IntegerField()
    entered_by_user = models.CharField(max_length=50, blank=True)
    date_entered = models.DateField()
    user_ip_address = models.CharField(max_length=50, blank=True)

    class Meta:
        managed = False
        db_table = 'announced_pu_results'

# Create your models here.
