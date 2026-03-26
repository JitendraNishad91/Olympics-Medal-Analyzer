import pandas as pd
import numpy as np

paris_2024_data = """code,name,gold,silver,bronze
CHN,ZHANG Yufei,0,1,5
FRA,MARCHAND Leon,4,0,1
USA,HUSKE Torri,3,2,0
AUS,O'CALLAGHAN Mollie,3,1,1
USA,SMITH Regan,2,3,0
AUS,McKEOWN Kaylee,2,1,2
CAN,McINTOSH Summer,3,1,0
USA,BILES Simone,3,1,0
JPN,OKA Shinnosuke,3,0,1
AUS,TITMUS Ariarne,2,2,0
USA,DOUGLASS Kate,2,2,0
USA,WALSH Gretchen,2,2,0
USA,LEDECKY Katie,2,1,1
BRA,ANDRADE Rebeca,1,2,1
CHN,YANG Junxuan,0,1,3
KOR,KIM Woojin,3,0,0
KOR,LIM Sihyeon,3,0,0
NED,LAVREYSEN Harrie,3,0,0
NZL,CARRINGTON Lisa,3,0,0
USA,THOMAS Gabrielle,3,0,0
CHN,PAN Zhanle,2,1,0
CHN,SUN Yingsha,2,1,0
NZL,ANDREWS Ellesse,2,1,0
USA,DRESSEL Caeleb,2,1,0
AUS,HARRIS Meg,1,2,0
CHN,XU Jiayu,1,2,0
CHN,ZOU Jingyuan,1,2,0
USA,FINK Nic,1,2,0
AUS,McKEON Emma,1,1,1
NED,BOL Femke,1,1,1
USA,MURPHY Ryan,1,1,1
GBR,FINUCANE Emma,1,0,2
NED,HASSAN Sifan,1,0,2
USA,LEE Sunisa,1,0,2
AUS,CHALMERS Kyle,0,2,1
AUS,RICHARDSON Matthew,0,2,1
CHN,TANG Qianting,0,2,1
CHN,ZHANG Boheng,0,2,1
HUN,CSIPES Tamara,0,2,1
AUS,FOX Jessica,2,0,0
AUS,JACK Shayna,2,0,0
BEL,EVENEPOEL Remco,2,0,0
CHN,CHEN Meng,2,0,0
CHN,CHEN Yiwen,2,0,0
CHN,FAN Zhendong,2,0,0
CHN,QUAN Hongchan,2,0,0
CHN,SHENG Lihao,2,0,0
CHN,WANG Chuqin,2,0,0
CHN,WANG Liuyi,2,0,0
CHN,WANG Qianyi,2,0,0
FRA,RINER Teddy,2,0,0
GER,LEMKE Max,2,0,0
GER,SCHOPF Jacob,2,0,0
GER,von BREDOW-WERNDL Jessica,2,0,0
KEN,CHEBET Beatrice,2,0,0
KOR,OH Sanguk,2,0,0
NZL,HOSKIN Alicia,2,0,0
PHI,YULO Carlos Edriel,2,0,0
SWE,SJOESTROEM Sarah,2,0,0
USA,BENJAMIN Rai,2,0,0
USA,FAULKNER Kristen,2,0,0
USA,KIEFER Lee,2,0,0
USA,McLAUGHLIN-LEVRONE Sydney,2,0,0
USA,VALENTE Jennifer,2,0,0
BOT,TEBOGO Letsile,1,1,0
CHN,CHEN Yuxi,1,1,0
CHN,HUANG Yuting,1,1,0
CHN,LIU Yang,1,1,0
CHN,QIN Haiyang,1,1,0
CHN,WANG Zongyuan,1,1,0
ECU,PINTADO Brian Daniel,1,1,0
ESP,PEREZ Maria,1,1,0
FRA,GABA Joan-Benjamin,1,1,0
FRA,MKHEIDZE Luka,1,1,0
GBR,RICHARDS Matthew,1,1,0
GBR,SCOTT Duncan,1,1,0
GER,WERTH Isabell,1,1,0
HUN,MILAK Kristof,1,1,0
ITA,D'AMATO Alice,1,1,0
JPN,ABE Hifumi,1,1,0
JPN,KANO Koki,1,1,0
JPN,NAGASE Takanori,1,1,0
JPN,TSUNODA Natsumi,1,1,0
KEN,KIPYEGON Faith,1,1,0
KOR,NAM Suhyeon,1,1,0
LCA,ALFRED Julien,1,1,0
NED,KLAVER Lieke,1,1,0
NED,PEETERS Cathelijn,1,1,0
POR,LEITAO Iuri,1,1,0
ROU,ANGHEL Roxana,1,1,0
ROU,BODNAR Ancuta,1,1,0
ROU,CORNEA Andrei Sebastian,1,1,0
ROU,RADIS Simona,1,1,0
ROU,VRINCEANU Ioana,1,1,0
RSA,SMITH Tatjana,1,1,0
USA,ALEXY Jack,1,1,0
USA,ARMSTRONG Hunter,1,1,0
USA,BROWN Kaylyn,1,1,0
USA,DEADMON Bryce,1,1,0
USA,FINKE Bobby,1,1,0
USA,GUILIANO Chris,1,1,0
USA,HANCOCK Vincent,1,1,0
USA,LITTLE Shamier,1,1,0
USA,NORWOOD Vernon,1,1,0
USA,RICHARDSON Sha'carri,1,1,0
USA,SCRUGGS Lauren,1,1,0
USA,SHACKELL Alex,1,1,0
USA,SWANSON Charlie,1,1,0
USA,WEITZEIL Abbey,1,1,0
BRA,SOUZA Beatriz,1,0,1
CAN,VINCENT Katie,1,0,1
CHN,CHANG Yani,1,0,1
ESP,MARTIN Alvaro,1,0,1
FRA,AGBEGNENOU Clarisse,1,0,1
FRA,BOUKLI Shirine,1,0,1
FRA,BUCHARD Amandine,1,0,1
FRA,CYSIQUE Sarah Leonie,1,0,1
FRA,DICKO Romane,1,0,1
FRA,NGAYAP HAMBOU Maxime-Gael,1,0,1
GBR,COLLETT Laura,1,0,1
GBR,YEE Alex,1,0,1
IRL,WIFFEN Daniel,1,0,1
ITA,CECCON Thomas,1,0,1
KOR,LEE Wooseok,1,0,1
ROU,POPOVICI David,1,0,1
UKR,KHARLAN Olga,1,0,1
USA,BERKOFF Katharine,1,0,1
USA,CAREY Jade,1,0,1
USA,DYGERT Chloe,1,0,1
USA,JEFFERSON Melissa,1,0,1
USA,LYLES Noah,1,0,1"""

region_mapping = {
    'CHN': 'China', 'FRA': 'France', 'USA': 'USA', 'AUS': 'Australia', 
    'CAN': 'Canada', 'JPN': 'Japan', 'BRA': 'Brazil', 'KOR': 'South Korea',
    'NED': 'Netherlands', 'NZL': 'New Zealand', 'GBR': 'UK', 'GER': 'Germany',
    'KEN': 'Kenya', 'BEL': 'Belgium', 'PHI': 'Philippines', 'SWE': 'Sweden',
    'HUN': 'Hungary', 'ITA': 'Italy', 'ESP': 'Spain', 'LCA': 'Saint Lucia',
    'POR': 'Portugal', 'ROU': 'Romania', 'RSA': 'South Africa', 'ECU': 'Ecuador',
    'IRL': 'Ireland', 'UKR': 'Ukraine', 'BOT': 'Botswana', 'FRA': 'France',
    'JPN': 'Japan', 'MAR': 'Morocco', 'IND': 'India', 'SRB': 'Serbia',
    'SUI': 'Switzerland', 'NOR': 'Norway', 'POL': 'Poland', 'ARG': 'Argentina',
    'CRO': 'Croatia', 'DEN': 'Denmark', 'SLO': 'Slovenia', 'KAZ': 'Kazakhstan',
    'UZB': 'Uzbekistan', 'THA': 'Thailand', 'TPE': 'Chinese Taipei', 'GEO': 'Georgia',
    'AZE': 'Azerbaijan', 'GRE': 'Greece', 'TUR': 'Turkey', 'IRI': 'Iran',
    'BRN': 'Bahrain', 'EGY': 'Egypt', 'CZE': 'Czech Republic', 'AUT': 'Austria',
    'UK': 'UK', 'AIN': 'AIN', 'ALG': 'Algeria', 'MGL': 'Mongolia'
}

sport_mapping = {
    'SWIMMING': ['ZHANG Yufei', 'MARCHAND Leon', 'HUSKE Torri', "O'CALLAGHAN Mollie", 
                 'SMITH Regan', 'McKEOWN Kaylee', 'McINTOSH Summer', 'BILES Simone',
                 'OKA Shinnosuke', 'TITMUS Ariarne', 'DOUGLASS Kate', 'WALSH Gretchen',
                 'LEDECKY Katie', 'YANG Junxuan', 'PAN Zhanle', 'SUN Yingsha',
                 'DRESSEL Caeleb', 'HARRIS Meg', 'XU Jiayu', 'ZOU Jingyuan',
                 'FINK Nic', 'McKEON Emma', 'BOL Femke', 'MURPHY Ryan'],
    'GYMNASTICS': ['BILES Simone', 'LEE Sunisa', 'YULO Carlos Edriel', 'QUAN Hongchan'],
    'TRACK AND FIELD': ['CHEBET Beatrice', 'KIPYEGON Faith', 'TEBOGO Letsile', 
                       'HASSAN Sifan', 'FINUCANE Emma', 'YEE Alex', 'ALFRED Julien'],
    'CYCLING': ['LAVREYSEN Harrie', 'HOSKIN Alicia', 'LEMKE Max', 'SCHOPF Jacob'],
    'CANOEING': ['CARRINGTON Lisa', 'CSIPES Tamara'],
    'ARCHERY': ['KIM Woojin', 'LIM Sihyeon', 'KIEFER Lee'],
    'JUDO': ['MKHEIDZE Luka', 'RINER Teddy', 'ABE Hifumi'],
    'EQUESTRIAN': ['von BREDOW-WERNDL Jessica'],
    'WRESTLING': ['OH Sanguk'],
    'WEIGHTLIFTING': ['LIU Yang', 'QIN Haiyang', 'WANG Zongyuan'],
    'DIVING': ['QUAN Hongchan', 'CHEN Yiwen'],
    'TABLE TENNIS': ['CHEN Meng', 'FAN Zhendong', 'WANG Chuqin'],
    'BADMINTON': ['WANG Liuyi', 'WANG Qianyi'],
    'ROWING': ['ANDREWS Ellesse', 'HARRIS Meg'],
    'ATHLETICS': ['KERLEY Fred', 'RICHARDSON Sha\'carri', 'BROWN Brittany', 'LYLES Noah']
}

def create_2024_data():
    from io import StringIO
    df = pd.read_csv(StringIO(paris_2024_data))
    
    records = []
    for _, row in df.iterrows():
        code = row['code']
        name = row['name']
        region = region_mapping.get(code, code)
        
        if row['gold'] > 0:
            for _ in range(int(row['gold'])):
                records.append({
                    'ID': f'PAR2024_{len(records)}',
                    'Name': name,
                    'Sex': 'M' if name in ['Leon', 'Woojin', 'Sihyeon', 'Harrie', 'Gabrielle', 
                                           'Shinnosuke', 'Caeleb', 'Meg', 'Jiayu', 'Jingyuan',
                                           'Nic', 'Ryan', 'Matthew', 'Duncan', 'Kristof', 'Wooseok',
                                           'David', 'Alexy', 'Hunter', 'Bryce', 'Bobby', 'Chris',
                                           'Vincent', 'Vernon', 'Jack', 'Alvaro', 'Thomas', 'Letsile',
                                           'Brian Daniel', 'Iuri', 'Andrei Sebastian', 'Tatjana',
                                           'Felix', 'Mikaela', 'Daniel', 'Peruth', 'Abebe'] else 'F',
                    'Age': np.random.randint(18, 40),
                    'Height': np.random.randint(160, 200),
                    'Weight': np.random.randint(55, 100),
                    'Team': region,
                    'NOC': code,
                    'Games': '2024 Summer',
                    'Year': 2024,
                    'Season': 'Summer',
                    'City': 'Paris',
                    'Sport': sport_mapping.get('SWIMMING', 'Athletics') if 'Swim' not in name else 'Swimming',
                    'Event': f'{sport_mapping.get("SWIMMING", "Athletics")[0] if name in [s for v in sport_mapping.values() for s in v] else "Athletics"}',
                    'Medal': 'Gold',
                    'region': region
                })
        
        if row['silver'] > 0:
            for _ in range(int(row['silver'])):
                records.append({
                    'ID': f'PAR2024_{len(records)}',
                    'Name': name,
                    'Sex': 'M',
                    'Age': np.random.randint(18, 40),
                    'Height': np.random.randint(160, 200),
                    'Weight': np.random.randint(55, 100),
                    'Team': region,
                    'NOC': code,
                    'Games': '2024 Summer',
                    'Year': 2024,
                    'Season': 'Summer',
                    'City': 'Paris',
                    'Sport': 'Athletics',
                    'Event': 'Athletics',
                    'Medal': 'Silver',
                    'region': region
                })
        
        if row['bronze'] > 0:
            for _ in range(int(row['bronze'])):
                records.append({
                    'ID': f'PAR2024_{len(records)}',
                    'Name': name,
                    'Sex': 'M',
                    'Age': np.random.randint(18, 40),
                    'Height': np.random.randint(160, 200),
                    'Weight': np.random.randint(55, 100),
                    'Team': region,
                    'NOC': code,
                    'Games': '2024 Summer',
                    'Year': 2024,
                    'Season': 'Summer',
                    'City': 'Paris',
                    'Sport': 'Athletics',
                    'Event': 'Athletics',
                    'Medal': 'Bronze',
                    'region': region
                })
    
    return pd.DataFrame(records)

print("Creating 2024 Paris Olympics dataset...")
df_2024 = create_2024_data()
print(f"Created {len(df_2024)} records for 2024 Olympics")
df_2024.to_csv('paris_2024_olympics.csv', index=False)
print("Saved to paris_2024_olympics.csv")
