from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female')
    ]
    PLACE_CHOICES = [
        ('afzalpur,karnataka', 'Afzalpur, Karnataka'),
        ('ajjampur,karnataka', 'Ajjampur, Karnataka'),
        ('aland,karnataka', 'Aland, Karnataka'),
        ('alnavar,karnataka', 'Alnavar, Karnataka'),
        ('alur,karnataka', 'Alur, Karnataka'),
        ('anekal,karnataka', 'Anekal, Karnataka'),
        ('ankola,karnataka', 'Ankola, Karnataka'),
        ('annigeri,karnataka', 'Annigeri, Karnataka'),
        ('arkalgud,karnataka', 'Arkalgud, Karnataka'),
        ('arsikere,karnataka', 'Arsikere, Karnataka'),
        ('athni,karnataka', 'Athni, Karnataka'),
        ('aurad,karnataka', 'Aurad, Karnataka'),
        ('badami,karnataka', 'Badami, Karnataka'),
        ('bagalkot,karnataka', 'Bagalkot, Karnataka'),
        ('bagepalli,karnataka', 'Bagepalli, Karnataka'),
        ('bail-hongal,karnataka', 'Bail-Hongal, Karnataka'),
        ('ballari,karnataka', 'Ballari, Karnataka'),
        ('banavar,karnataka', 'Banavar, Karnataka'),
        ('bangalore-rural,karnataka', 'Bangalore Rural, Karnataka'),
        ('bangalore-urban,karnataka', 'Bangalore Urban, Karnataka'),
        ('bangarapet,karnataka', 'Bangarapet, Karnataka'),
        ('bannur,karnataka', 'Bannur, Karnataka'),
        ('bantval,karnataka', 'Bantval, Karnataka'),
        ('basavakalyan,karnataka', 'Basavakalyan, Karnataka'),
        ('basavana-bagevadi,karnataka', 'Basavana Bagevadi, Karnataka'),
        ('belagavi,karnataka', 'Belagavi, Karnataka'),
        ('belluru,karnataka', 'Belluru, Karnataka'),
        ('beltangadi,karnataka', 'Beltangadi, Karnataka'),
        ('belur,karnataka', 'Belur, Karnataka'),
        ('bengaluru,karnataka', 'Bengaluru, Karnataka'),
        ('bhadravati,karnataka', 'Bhadravati, Karnataka'),
        ('bhalki,karnataka', 'Bhalki, Karnataka'),
        ('bhatkal,karnataka', 'Bhatkal, Karnataka'),
        ('bidar,karnataka', 'Bidar, Karnataka'),
        ('bilgi,karnataka', 'Bilgi, Karnataka'),
        ('birur,karnataka', 'Birur, Karnataka'),
        ('byadgi,karnataka', 'Byadgi, Karnataka'),
        ('byndoor,karnataka', 'Byndoor, Karnataka'),
        ('canacona,karnataka', 'Canacona, Karnataka'),
        ('challakere,karnataka', 'Challakere, Karnataka'),
        ('chamrajnagar,karnataka', 'Chamrajnagar, Karnataka'),
        ('channagiri,karnataka', 'Channagiri, Karnataka'),
        ('channapatna,karnataka', 'Channapatna, Karnataka'),
        ('channarayapatna,karnataka', 'Channarayapatna, Karnataka'),
        ('chik-ballapur,karnataka', 'Chik Ballapur, Karnataka'),
        ('chikkaballapur,karnataka', 'Chikkaballapur, Karnataka'),
        ('chikkamagaluru,karnataka', 'Chikkamagaluru, Karnataka'),
        ('chiknayakanhalli,karnataka', 'Chiknayakanhalli, Karnataka'),
        ('chikodi,karnataka', 'Chikodi, Karnataka'),
        ('chincholi,karnataka', 'Chincholi, Karnataka'),
        ('chintamani,karnataka', 'Chintamani, Karnataka'),
        ('chitapur,karnataka', 'Chitapur, Karnataka'),
        ('chitradurga,karnataka', 'Chitradurga, Karnataka'),
        ('closepet,karnataka', 'Closepet, Karnataka'),
        ('coondapoor,karnataka', 'Coondapoor, Karnataka'),
        ('dakshina kannada,karnataka', 'Dakshina Kannada, Karnataka'),
        ('dandeli,karnataka', 'Dandeli, Karnataka'),
        ('davanagere,karnataka', 'Davanagere, Karnataka'),
        ('devanhalli,karnataka', 'Devanhalli, Karnataka'),
        ('dharwad,karnataka', 'Dharwad, Karnataka'),
        ('dod-ballapur,karnataka', 'Dod Ballapur, Karnataka'),
        ('french-rocks,karnataka', 'French Rocks, Karnataka'),
        ('gadag,karnataka', 'Gadag, Karnataka'),
        ('gadag-betageri,karnataka', 'Gadag-Betageri, Karnataka'),
        ('gajendragarh,karnataka', 'Gajendragarh, Karnataka'),
        ('gangawati,karnataka', 'Gangawati, Karnataka'),
        ('gangolli,karnataka', 'Gangolli, Karnataka'),
        ('gokak,karnataka', 'Gokak, Karnataka'),
        ('gokarna,karnataka', 'Gokarna, Karnataka'),
        ('goribidnur,karnataka', 'Goribidnur, Karnataka'),
        ('gorur,karnataka', 'Gorur, Karnataka'),
        ('gubbi,karnataka', 'Gubbi, Karnataka'),
        ('gudibanda,karnataka', 'Gudibanda, Karnataka'),
        ('guledagudda,karnataka', 'Guledagudda, Karnataka'),
        ('gundlupet,karnataka', 'Gundlupet, Karnataka'),
        ('gurmatkal,karnataka', 'Gurmatkal, Karnataka'),
        ('hadagalli,karnataka', 'Hadagalli, Karnataka'),
        ('haliyal,karnataka', 'Haliyal, Karnataka'),
        ('hampi,karnataka', 'Hampi, Karnataka'),
        ('hangal,karnataka', 'Hangal, Karnataka'),
        ('harihar,karnataka', 'Harihar, Karnataka'),
        ('harpanahalli,karnataka', 'Harpanahalli, Karnataka'),
        ('hassan,karnataka', 'Hassan, Karnataka'),
        ('haveri,karnataka', 'Haveri, Karnataka'),
        ('heggadadevankote,karnataka', 'Heggadadevankote, Karnataka'),
        ('hirekerur,karnataka', 'Hirekerur, Karnataka'),
        ('hiriyur,karnataka', 'Hiriyur, Karnataka'),
        ('holalkere,karnataka', 'Holalkere, Karnataka'),
        ('hole narsipur,karnataka', 'Hole Narsipur, Karnataka'),
        ('homnabad,karnataka', 'Homnabad, Karnataka'),
        ('honavar,karnataka', 'Honavar, Karnataka'),
        ('honnali,karnataka', 'Honnali, Karnataka'),
        ('hosanagara,karnataka', 'Hosanagara, Karnataka'),
        ('hosangadi,karnataka', 'Hosangadi, Karnataka'),
        ('hosdurga,karnataka', 'Hosdurga, Karnataka'),
        ('hoskote,karnataka', 'Hoskote, Karnataka'),
        ('hospet,karnataka', 'Hospet, Karnataka'),
        ('hubballi,karnataka', 'Hubballi, Karnataka'),
        ('hukeri,karnataka', 'Hukeri, Karnataka'),
        ('hungund,karnataka', 'Hungund, Karnataka'),
        ('hunsur,karnataka', 'Hunsur, Karnataka'),
        ('ilkal,karnataka', 'Ilkal, Karnataka'),
        ('indi,karnataka', 'Indi, Karnataka'),
        ('jagalur,karnataka', 'Jagalur, Karnataka'),
        ('jamkhandi,karnataka', 'Jamkhandi, Karnataka'),
        ('jevargi,karnataka', 'Jevargi, Karnataka'),
        ('kadur,karnataka', 'Kadur, Karnataka'),
        ('kalaburgi,karnataka', 'Kalaburgi, Karnataka'),
        ('kalghatgi,karnataka', 'Kalghatgi, Karnataka'),
        ('kampli,karnataka', 'Kampli, Karnataka'),
        ('kankanhalli,karnataka', 'Kankanhalli, Karnataka'),
        ('karkala,karnataka', 'Karkala, Karnataka'),
        ('karwar,karnataka', 'Karwar, Karnataka'),
        ('kavalur,karnataka', 'Kavalur, Karnataka'),
        ('kerur,karnataka', 'Kerur, Karnataka'),
        ('khanapur,karnataka', 'Khanapur, Karnataka'),
        ('kodagu,karnataka', 'Kodagu, Karnataka'),
        ('kodigenahalli,karnataka', 'Kodigenahalli, Karnataka'),
        ('kodlipet,karnataka', 'Kodlipet, Karnataka'),
        ('kolar,karnataka', 'Kolar, Karnataka'),
        ('kollegal,karnataka', 'Kollegal, Karnataka'),
        ('konanur,karnataka', 'Konanur, Karnataka'),
        ('konnur,karnataka', 'Konnur, Karnataka'),
        ('koppa,karnataka', 'Koppa, Karnataka'),
        ('koppal,karnataka', 'Koppal, Karnataka'),
        ('koratagere,karnataka', 'Koratagere, Karnataka'),
        ('kotturu,karnataka', 'Kotturu, Karnataka'),
        ('krishnarajpet,karnataka', 'Krishnarajpet, Karnataka'),
        ('kudachi,karnataka', 'Kudachi, Karnataka'),
        ('kudligi,karnataka', 'Kudligi, Karnataka'),
        ('kumsi,karnataka', 'Kumsi, Karnataka'),
        ('kumta,karnataka', 'Kumta, Karnataka'),
        ('kundgol,karnataka', 'Kundgol, Karnataka'),
        ('kunigal,karnataka', 'Kunigal, Karnataka'),
        ('kurgunta,karnataka', 'Kurgunta, Karnataka'),
        ('kushalnagar,karnataka', 'Kushalnagar, Karnataka'),
        ('kushtagi,karnataka', 'Kushtagi, Karnataka'),
        ('lakshmeshwar,karnataka', 'Lakshmeshwar, Karnataka'),
        ('lingsugur,karnataka', 'Lingsugur, Karnataka'),
        ('londa,karnataka', 'Londa, Karnataka'),
        ('maddagiri,karnataka', 'Maddagiri, Karnataka'),
        ('maddur,karnataka', 'Maddur, Karnataka'),
        ('madikeri,karnataka', 'Madikeri, Karnataka'),
        ('magadi,karnataka', 'Magadi, Karnataka'),
        ('mahalingpur,karnataka', 'Mahalingpur, Karnataka'),
        ('malavalli,karnataka', 'Malavalli, Karnataka'),
        ('malpe,karnataka', 'Malpe, Karnataka'),
        ('malur,karnataka', 'Malur, Karnataka'),
        ('mandya,karnataka', 'Mandya, Karnataka'),
        ('mangaluru,karnataka', 'Mangaluru, Karnataka'),
        ('manipal,karnataka', 'Manipal, Karnataka'),
        ('manvi,karnataka', 'Manvi, Karnataka'),
        ('mayakonda,karnataka', 'Mayakonda, Karnataka'),
        ('melukote,karnataka', 'Melukote, Karnataka'),
        ('mudbidri,karnataka', 'Mudbidri, Karnataka'),
        ('muddebihal,karnataka', 'Muddebihal, Karnataka'),
        ('mudgal,karnataka', 'Mudgal, Karnataka'),
        ('mudgere,karnataka', 'Mudgere, Karnataka'),
        ('mudhol,karnataka', 'Mudhol, Karnataka'),
        ('mulbagal,karnataka', 'Mulbagal, Karnataka'),
        ('mulgund,karnataka', 'Mulgund, Karnataka'),
        ('mulki,karnataka', 'Mulki, Karnataka'),
        ('mundargi,karnataka', 'Mundargi, Karnataka'),
        ('mundgod,karnataka', 'Mundgod, Karnataka'),
        ('munirabad,karnataka', 'Munirabad, Karnataka'),
        ('murudeshwara,karnataka', 'Murudeshwara, Karnataka'),
        ('mysuru,karnataka', 'Mysuru, Karnataka'),
        ('nagamangala,karnataka', 'Nagamangala, Karnataka'),
        ('nanjangud,karnataka', 'Nanjangud, Karnataka'),
        ('narasimharajapura,karnataka', 'Narasimharajapura, Karnataka'),
        ('naregal,karnataka', 'Naregal, Karnataka'),
        ('nargund,karnataka', 'Nargund, Karnataka'),
        ('navalgund,karnataka', 'Navalgund, Karnataka'),
        ('nelamangala,karnataka', 'Nelamangala, Karnataka'),
        ('nyamti,karnataka', 'Nyamti, Karnataka'),
        ('pangala,karnataka', 'Pangala, Karnataka'),
        ('pavugada,karnataka', 'Pavugada, Karnataka'),
        ('piriyapatna,karnataka', 'Piriyapatna, Karnataka'),
        ('ponnampet,karnataka', 'Ponnampet, Karnataka'),
        ('puttur,karnataka', 'Puttur, Karnataka'),
        ('rabkavi,karnataka', 'Rabkavi, Karnataka'),
        ('raichur,karnataka', 'Raichur, Karnataka'),
        ('ramanagara,karnataka', 'Ramanagara, Karnataka'),
        ('ranibennur,karnataka', 'Ranibennur, Karnataka'),
        ('raybag,karnataka', 'Raybag, Karnataka'),
        ('robertsonpet,karnataka', 'Robertsonpet, Karnataka'),
        ('ron,karnataka', 'Ron, Karnataka'),
        ('sadalgi,karnataka', 'Sadalgi, Karnataka'),
        ('sagar,karnataka', 'Sagar, Karnataka'),
        ('sakleshpur,karnataka', 'Sakleshpur, Karnataka'),
        ('sandur,karnataka', 'Sandur, Karnataka'),
        ('sanivarsante,karnataka', 'Sanivarsante, Karnataka'),
        ('sankeshwar,karnataka', 'Sankeshwar, Karnataka'),
        ('sargur,karnataka', 'Sargur, Karnataka'),
        ('saundatti,karnataka', 'Saundatti, Karnataka'),
        ('savanur,karnataka', 'Savanur, Karnataka'),
        ('seram,karnataka', 'Seram, Karnataka'),
        ('shahabad,karnataka', 'Shahabad, Karnataka'),
        ('shahpur,karnataka', 'Shahpur, Karnataka'),
        ('shiggaon,karnataka', 'Shiggaon, Karnataka'),
        ('shikarpur,karnataka', 'Shikarpur, Karnataka'),
        ('shimoga,karnataka', 'Shimoga, Karnataka'),
        ('shirhatti,karnataka', 'Shirhatti, Karnataka'),
        ('shorapur,karnataka', 'Shorapur, Karnataka'),
        ('shrirangapattana,karnataka', 'Shrirangapattana, Karnataka'),
        ('siddapur,karnataka', 'Siddapur, Karnataka'),
        ('sidlaghatta,karnataka', 'Sidlaghatta, Karnataka'),
        ('sindgi,karnataka', 'Sindgi, Karnataka'),
        ('sindhnur,karnataka', 'Sindhnur, Karnataka'),
        ('sira,karnataka', 'Sira, Karnataka'),
        ('sirsi,karnataka', 'Sirsi, Karnataka'),
        ('siruguppa,karnataka', 'Siruguppa, Karnataka'),
        ('someshwar,karnataka', 'Someshwar, Karnataka'),
        ('somvarpet,karnataka', 'Somvarpet, Karnataka'),
        ('sorab,karnataka', 'Sorab, Karnataka'),
        ('sravana belgola,karnataka', 'Sravana Belgola, Karnataka'),
        ('sringeri,karnataka', 'Sringeri, Karnataka'),
        ('srinivaspur,karnataka', 'Srinivaspur, Karnataka'),
        ('sulya,karnataka', 'Sulya, Karnataka'),
        ('suntikoppa,karnataka', 'Suntikoppa, Karnataka'),
        ('talikota,karnataka', 'Talikota, Karnataka'),
        ('tarikere,karnataka', 'Tarikere, Karnataka'),
        ('tekkalakote,karnataka', 'Tekkalakote, Karnataka'),
        ('terdal,karnataka', 'Terdal, Karnataka'),
        ('tiptur,karnataka', 'Tiptur, Karnataka'),
        ('tirthahalli,karnataka', 'Tirthahalli, Karnataka'),
        ('tirumakudal narsipur,karnataka', 'Tirumakudal Narsipur, Karnataka'),
        ('tumakuru,karnataka', 'Tumakuru, Karnataka'),
        ('turuvekere,karnataka', 'Turuvekere, Karnataka'),
        ('udupi,karnataka', 'Udupi, Karnataka'),
        ('ullal,karnataka', 'Ullal, Karnataka'),
        ('uttar kannada,karnataka', 'Uttar Kannada, Karnataka'),
        ('vadigenhalli,karnataka', 'Vadigenhalli, Karnataka'),
        ('vijayapura,karnataka', 'Vijayapura, Karnataka'),
        ('virarajendrapet,karnataka', 'Virarajendrapet, Karnataka'),
        ('wadi,karnataka', 'Wadi, Karnataka'),
        ('yadgir,karnataka', 'Yadgir, Karnataka'),
        ('yelahanka,karnataka', 'Yelahanka, Karnataka'),
        ('yelandur,karnataka', 'Yelandur, Karnataka'),
        ('yelbarga,karnataka', 'Yelbarga, Karnataka'),
        ('yellapur,karnataka', 'Yellapur, Karnataka')
    ]

    username = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=20, null=True)
    dob = models.DateField(null=True)
    email = models.EmailField()
    mob_number = models.CharField(max_length=10, null=True)
    age = models.IntegerField(null=True)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, default='male')
    place = models.TextField(choices=PLACE_CHOICES, default='sirsi,karnataka')

    def __str__(self):
        return f"User: {self.username}"

class Physique(models.Model):
    username = models.OneToOneField(User, on_delete=models.CASCADE)
    weight = models.DecimalField(max_digits=5, decimal_places=2,null=True)
    height = models.IntegerField(null=True)
    bmi = models.DecimalField(max_digits=5, decimal_places=2,null=True)
    bmi_status = models.CharField(max_length=20, default="normal")
    bmr = models.DecimalField(max_digits=7, decimal_places=2,null=True)
    stride = models.DecimalField(max_digits=7, decimal_places=2,null=True)

    def __str__(self):
        return f"User: {self.username}"

class FoodHabit(models.Model):
    FOOD_TYPE_CHOICES = [
        ('veg', 'Vegetarian'),
        ('non_veg', 'Non-Vegetarian')
    ]
    REGION_CHOICES = [
        ('north', 'North'),
        ('south', 'South')
    ]

    username = models.OneToOneField(User, on_delete=models.CASCADE)
    food_type = models.CharField(max_length=10, choices=FOOD_TYPE_CHOICES, default='veg')
    region = models.CharField(max_length=10, choices=REGION_CHOICES, default='south')

    def __str__(self):
        return f"User: {self.username}"

class Target(models.Model):
    username = models.OneToOneField(User, on_delete=models.CASCADE)
    start_date = models.DateField(null=True)
    target_weight = models.DecimalField(max_digits=5, decimal_places=2,null=True)
    current_weight = models.DecimalField(max_digits=5, decimal_places=2,null=True)

    def __str__(self):
        return f"User: {self.username}"

class Work(models.Model):
    work_choice=[('Nothing', 'Nothing'), ('Household works', 'Household works'), ('Office work', 'Office work'), ('Sports Exercises', 'Sports Exercises'), ('GYM trainings','GYM trainings')]
    intensity_choice = [(1,'1'),(2,'2'),(3,'3'),(4,'4'),(5,'5')]
    username = models.OneToOneField(User, on_delete=models.CASCADE)
    work = models.CharField(max_length=50, choices=work_choice,null=True)
    intensity = models.IntegerField(null=True, choices=intensity_choice)
    work_calorie = models.DecimalField(max_digits=7, decimal_places=2,null=True)

    def __str__(self):
        return f"User: {self.username}"

class CalorieChart(models.Model):
    username = models.OneToOneField(User, on_delete=models.CASCADE)
    intention = models.CharField(max_length=50,null=True)
    calorie_intake = models.DecimalField(max_digits=7, decimal_places=2,null=True)
    calorie_burnt = models.DecimalField(max_digits=7, decimal_places=2,null=True)
    factor = models.DecimalField(max_digits=7, decimal_places=2,null=True)
    breakfast = models.DecimalField(max_digits=7, decimal_places=2,null=True)
    lunch = models.DecimalField(max_digits=7, decimal_places=2,null=True)
    dinner = models.DecimalField(max_digits=7, decimal_places=2,null=True)
    days_required = models.IntegerField(null=True)

    def __str__(self):
        return f"User: {self.username}"

class DietMemory(models.Model):
    username = models.OneToOneField(User, on_delete=models.CASCADE)
    diet_memory1 = models.TextField(max_length=65, default='0')
    diet_memory2 = models.TextField(max_length=65, default='0')
    diet_memory3 = models.TextField(max_length=65, default='0')
    last_query = models.DateField(null=True)
    break_fast = models.TextField(null=True)
    lunch = models.TextField(null=True)
    dinner = models.TextField(null=True)
    def __str__(self):
        return f"User: {self.username}"

class Temperature(models.Model):
    username = models.OneToOneField(User, on_delete=models.CASCADE)
    city = models.TextField(null=True)
    state = models.TextField(null=True)
    co_ordinates = models.TextField(null=True)
    current_temperature = models.IntegerField(null=True)
    avg_temperature = models.IntegerField(null=True)
    def __str__(self):
        return f"User: {self.username}"

class GoogleFit(models.Model):
    username = models.OneToOneField(User, on_delete=models.CASCADE)
    google_fit_access_token = models.TextField(blank=True, null=True)
    google_fit_refresh_token = models.TextField(blank=True, null=True)

    daily_calorie =  models.DecimalField(max_digits=7, decimal_places=2,null=True)
    weekly_calorie = models.DecimalField(max_digits=10, decimal_places=2,null=True)
    calorie_list = models.TextField(blank=True, null=True)
    average_calorie = models.IntegerField(default=0)

    daily_sleep = models.DecimalField(max_digits=7, decimal_places=2, null=True)
    weekly_sleep = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    sleep_list = models.TextField(blank=True, null=True)
    average_sleep = models.IntegerField(default=0)

    google_fit_connection_status = models.IntegerField(default=0)
    login_time = models.FloatField(default=0.00)
    def __str__(self):
        return f"User: {self.username}"

class Genetics(models.Model):
    username = models.OneToOneField(User, on_delete=models.CASCADE)
    father_bmi = models.FloatField(default=0.00)
    mother_bmi = models.FloatField(default=0.00)
    father_age = models.FloatField(default=0.00)
    mother_age = models.FloatField(default=0.00)
    status = models.TextField(blank=True, null=True, )
    genetic_score = models.IntegerField(null=True)
    conclusion = models.TextField(blank=True, null=True, )
    def __str__(self):
        return f"User: {self.username}"
