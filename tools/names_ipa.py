# How Bible names are said (US church usage), where the voice's own guess is wrong.
SAY = dict(x.split('=') for x in """
Israel=ˈɪzɹiəl Pilate=pˈaɪlət Judea=dʒuːdˈiːə Judean=dʒuːdˈiːən Sheol=ʃˈiːoʊl Capernaum=kəpˈɜːniəm Zechariah=zˌɛkəɹˈaɪə
Magdalene=mˈæɡdəlˌiːn Solomon=sˈɑːləmən Sadducees=sˈædʒəsˌiːz Levi=lˈiːvaɪ Caiaphas=kˈaɪəfəs Bethlehem=bˈɛθləhˌɛm
Beelzebul=biˈɛlzᵻbˌʌl Hosanna=hoʊzˈænə Sanhedrin=sænhˈiːdɹən Ephraim=ˈiːfɹiəm Herodias=hɛɹˈoʊdiəs Jairus=dʒˈaɪɹəs
Nathanael=nəθˈænjəl Noah=nˈoʊə Sodom=sˈɑːdəm Manasseh=mənˈæsə Lebanon=lˈɛbənən Arimathea=ˌæɹᵻməθˈiːə Alphaeus=ælfˈiːəs
Galilean=ɡˌælᵻlˈiːən Galileans=ɡˌælᵻlˈiːənz Zacchaeus=zækˈiːəs Philistia=fᵻlˈɪstiə Simeon=sˈɪmiən Cana=kˈeɪnə
Bethphage=bˈɛθfədʒi Nazarene=nˌæzɚɹˈiːn Cyrene=saɪɹˈiːni Golgotha=ɡˈɑːlɡəθə Herodians=hɛɹˈoʊdiənz Canaan=kˈeɪnən
Canaanite=kˈeɪnənˌaɪt Canaanites=kˈeɪnənˌaɪts Gennesaret=ɡᵻnˈɛsɚɹət Gerasenes=ɡˈɛɹəsˌiːnz Gadarenes=ɡˈædɚɹˌiːnz Rahab=ɹˈeɪhæb
Zerubbabel=zɚɹˈʌbəbəl Shealtiel=ʃiˈæltiəl Eliakim=ᵻlˈaɪəkˌɪm Obed=ˈoʊbɛd Boaz=bˈoʊæz Nahshon=nˈɑːʃɑːn Amminadab=əmˈɪnədˌæb
Hezron=hˈɛzɹən Perez=pˈɛɹɛz Tiberias=taɪbˈɪɹiəs Tiberius=taɪbˈɪɹiəs Siloam=saɪlˈoʊəm Abijah=əbˈaɪdʒə Zebulun=zˈɛbjələn
Naphtali=nˈæftəlaɪ Decapolis=dᵻkˈæpəlɪs Caesarea=sˌɛsəɹˈiːə Philippi=fᵻlˈɪpaɪ Eli=ˈiːlaɪ Thaddaeus=θˈædiəs Bartimaeus=bˌɑːɹtᵻmˈiːəs
Timaeus=taɪmˈiːəs Rabboni=ɹæbˈoʊnaɪ Chorazin=koʊɹˈeɪzᵻn Sihon=sˈaɪhɑːn Joses=dʒˈoʊsiːz Shechem=ʃˈɛkəm Succoth=sˈʌkəθ
Gilead=ɡˈɪliəd Melchi=mˈɛlkaɪ Mattathias=mˌætəθˈaɪəs Gethsemane=ɡɛθsˈɛməni Salome=səlˈoʊmi Rehoboam=ɹˌiːəbˈoʊəm
Jeroboam=dʒˌɛɹəbˈoʊəm Asa=ˈeɪsə Jehoshaphat=dʒᵻhˈɑːʃəfˌæt Joram=dʒˈɔːɹəm Jotham=dʒˈoʊθəm Ahaz=ˈeɪhæz Amon=ˈeɪmən
Jeconiah=dʒˌɛkənˈaɪə Abiud=əbˈaɪəd Azor=ˈeɪzɔːɹ Zadok=zˈeɪdɑːk Achim=ˈeɪkᵻm Eliud=ᵻlˈaɪəd Eleazar=ˌɛliˈeɪzɚ Eloi=ˈiːloʊˌaɪ
Rachel=ɹˈeɪtʃəl Archelaus=ˌɑːɹkᵻlˈeɪəs Idumea=ˌɪdʒuːmˈiːə Boanerges=bˌoʊənˈɜːdʒiːz Ninevites=nˈɪnəvˌaɪts Dathan=dˈeɪθən
Abiram=əbˈaɪɹəm Baal=bˈeɪəl Peor=pˈiːɔːɹ Phinehas=fˈɪniəs Mizar=mˈaɪzɑːɹ Agur=ˈeɪɡɚ Jakeh=dʒˈeɪkə Ithiel=ˈɪθiəl
Ishmaelites=ˈɪʃmiəlˌaɪts Gebal=ɡˈiːbəl Amalek=ˈæməlˌɛk Sisera=sˈɪsɚɹə Jabin=dʒˈeɪbᵻn Kishon=kˈaɪʃɑːn Zebah=zˈiːbə
Zalmunna=zælmˈʌnə Ephrathah=ˈɛfɹəθə Jaar=dʒˈeɪɚ Pontius=pˈɑːnʃəs Ituraea=ˌɪtʃəɹˈiːə Abilene=ˌæbᵻlˈiːni Heli=hˈiːlaɪ
Amos=ˈeɪməs Nahum=nˈeɪhəm Esli=ˈɛslaɪ Naggai=nˈæɡaɪ Maath=mˈeɪæθ Semein=sˈɛmiən Josech=dʒˈoʊsɛk Joanan=dʒoʊˈænən
Rhesa=ɹˈiːsə Neri=nˈɪɹaɪ Addi=ˈædaɪ Eliezer=ˌɛliˈiːzɚ Jonam=dʒˈoʊnəm Melea=mˈiːliə Arni=ˈɑːɹnaɪ Er=ˈɜː Reu=ɹˈiːuː
Peleg=pˈiːlɛɡ Eber=ˈiːbɚ Shelah=ʃˈiːlə Arphaxad=ɑːɹfˈæksæd Lamech=lˈeɪmɛk Methuselah=mᵻθˈuːzələ Enoch=ˈiːnək Enosh=ˈiːnɑːʃ
Mahalalel=məhˈeɪləlˌɛl Malchus=mˈælkəs Higgaion=hᵻɡˈaɪɑːn Gomorrah=ɡəmˈɔːɹə Meshech=mˈiːʃɛk Kedar=kˈiːdɚ Augustus=ɔːɡˈʌstəs
Quirinius=kwᵻɹˈɪniəs Phanuel=fˈænjuəl Negev=nˈɛɡɛv Ophir=ˈoʊfɚ Zarephath=zˈæɹəfˌæθ Naaman=nˈeɪəmən Cephas=sˈiːfəs
Israelite=ˈɪzɹiəlˌaɪt Israelites=ˈɪzɹiəlˌaɪts Seba=sˈiːbə Emmaus=ᵻmˈeɪəs Cleopas=klˈiːəpəs Clopas=klˈoʊpəs Tamar=tˈeɪmɑːɹ
Tabor=tˈeɪbɚ Melchizedek=mɛlkˈɪzədˌɛk Abba=ˈɑːbə Talitha=tˈælᵻθə Magadan=mˈæɡədˌæn Aenon=ˈiːnən Salim=sˈeɪlᵻm
Syrophoenician=sˌaɪɹoʊfənˈiːʃən Ephphatha=ˈɛfəθə Theophilus=θiˈɑːfᵻləs Sychar=sˈaɪkɑːɹ Philemon=faɪlˈiːmən Job=dʒˈoʊb
Nebuchadnezzar=nˌɛbəkədnˈɛzɚ Mephibosheth=mᵻfˈɪbəʃˌɛθ Habakkuk=həbˈækək Annas=ˈænəs Bethany=bˈɛθəni Barabbas=bəɹˈæbəs
Judas=dʒˈuːdəs Didymus=dˈɪdᵻməs Zerah=zˈɪɹə Matthan=mˈæθən Moab=mˈoʊæb Nain=nˈeɪɪn Meribah=mˈɛɹᵻbə Raca=ɹˈɑːkə Baca=bˈeɪkə
Abiathar=əbˈaɪəθɚ Shem=ʃˈɛm Syria=sˈɪɹiə Assyria=əsˈɪɹiə Jezebel=dʒˈɛzəbˌɛl Selah=sˈiːlə denarii=dᵻnˈɛɹiˌaɪ denarius=dᵻnˈɛɹiəs
Balaam=bˈeɪləm Naomi=neɪˈoʊmi Barnabas=bˈɑːɹnəbəs Hagar=hˈeɪɡɑːɹ Gideon=ɡˈɪdiən Esau=ˈiːsɔː Caleb=kˈeɪləb Laban=lˈeɪbən
Rebekah=ɹᵻbˈɛkə Joash=dʒˈoʊæʃ Silas=sˈaɪləs Sarai=sˈɛɹaɪ Achan=ˈeɪkən Gibeon=ɡˈɪbiən Barak=bˈɛɹæk Philistines=fˈɪləstˌiːnz
Philistine=fˈɪləstˌiːn Uriah=jʊɹˈaɪə Naboth=nˈeɪbɑːθ Nineveh=nˈɪnəvə Ephesus=ˈɛfəsəs Ishmael=ˈɪʃmiəl Balak=bˈeɪlæk Ezekiel=ᵻzˈiːkiəl
Aquila=ˈækwᵻlə Onesimus=oʊnˈɛsᵻməs Bezalel=bˈɛzəlˌɛl Jael=dʒˈeɪəl Jehoiada=dʒᵻhˈɔɪədə Levites=lˈiːvaɪts Levite=lˈiːvaɪt Darius=dəɹˈaɪəs
Baruch=bˈɛɹək Gamaliel=ɡəmˈeɪliəl Ananias=ˌænənˈaɪəs Eutychus=jˈuːtᵻkəs Abimelech=əbˈɪməlˌɛk Ahimelech=əhˈɪməlˌɛk Leah=lˈiːə
Oholiab=oʊhˈoʊliˌæb Hebron=hˈiːbɹən Orpah=ˈɔːɹpə Doeg=dˈoʊɛɡ Abishai=ˈæbɪʃˌaɪ Adonijah=ˌædənˈaɪdʒə Jehoiachin=dʒᵻhˈɔɪəkᵻn
Benaiah=bənˈeɪə Shadrach=ʃˈædɹæk Meshach=mˈiːʃæk Abednego=əbˈɛdnᵻɡˌoʊ Belshazzar=bɛlʃˈæzɚ Cornelius=kɔːɹnˈiːliəs Berea=bəɹˈiːə
Agrippa=əɡɹˈɪpə Gerar=ɡᵻɹˈɑːɹ Puah=pjˈuːə Bochim=bˈoʊkᵻm Dagon=dˈeɪɡɑːn Amalekites=ˈæmələkˌaɪts Shemaiah=ʃəmˈeɪə Aram=ˈɛɹəm
Gehazi=ɡᵻhˈeɪzaɪ Athaliah=ˌæθəlˈaɪə Jahaziel=dʒəhˈeɪziəl Beracah=bˈɛɹəkə Artaxerxes=ˌɑːɹtəzˈɜːksiːz Xerxes=zˈɜːksiːz Purim=pˈʊɹᵻm
Ebed-melech=ˈiːbɛdmˌiːlɛk Haggai=hˈæɡaɪ Prochorus=pɹˈɑːkɚɹəs Nicanor=naɪkˈeɪnɚ Timon=tˈaɪmən Parmenas=pˈɑːɹmənəs Nicolas=nˈɪkələs
Tabitha=tˈæbᵻθə Dionysius=dˌaɪənˈɪʃəs Damaris=dˈæmɚɹɪs Achaia=əkˈeɪə Demetrius=dᵻmˈiːtɹiəs Epaphroditus=ᵻpˌæfɹədˈaɪtəs Onesiphorus=ˌoʊnəsˈɪfɚɹəs
Patmos=pˈætməs Bethel=bˈɛθəl Mahlah=mˈɑːlə Lo-debar=loʊdˈiːbɑːɹ Sanballat=sænbˈælət Hobab=hˈoʊbæb Haman=hˈeɪmən
Samaria=səmˈɛɹiə Jezreel=dʒˈɛzɹiəl Michal=mˈaɪkəl Festus=fˈɛstəs Felix=fˈiːlɪks Miriam=mˈɪɹiəm
Qbows=bˈaʊz Qlive=lˈɪv Qtears=tˈɛɹz Qlives=lˈɪvz Qlivesn=lˈaɪvz Qread=ɹˈɛd Qreed=ɹˈiːd Qbow=bˈoʊ Qbeau=bˈoʊz Qsow=sˈoʊ Qtear=tˈɛɹ Qteer=tˈɪɹ Qteers=tˈɪɹz Qclose=klˈoʊs Qrefuse=ɹˈɛfjuːs Qpresent=pɹᵻzˈɛnt
Ephron=ˈiːfɹɑːn Smyrna=smˈɜːnə Colossae=kəlˈɑːsi Laodicea=leɪˌoʊdəsˈiːə Onesimus=oʊnˈɛsəməs Tychicus=tˈɪkəkəs
""".split())

# More names for the rest of the New Testament, said the way English-speaking churches usually say them.
SAY_NT = {}
for line in """
Abaddon əbˈædən|Absalom ˈæbsələm|Achaicus əkˈeɪɪkəs|Adramyttian ˌædɹəmˈɪɾiən|Adriatic ˌeɪdɹiˈæɾɪk|Aeneas ɪnˈiːəs|Agabus ˈæɡəbəs|Akeldama əkˈɛldəmə
Amphipolis æmfˈɪpəlɪs|Ampliatus ˌæmpliˈeɪɾəs|Andronicus ændɹˈɑːnɪkəs|Antioch ˈæntiˌɑːk|Antipas ˈæntɪpəs|Antipatris æntˈɪpətɹɪs|Apelles əpˈɛliːz|Apollonia ˌæpəlˈoʊniə
Apollos əpˈɑːləs|Apollyon əpˈɑːljən|Apphia ˈæfiə|Appius ˈæpiəs|Archippus ɑːɹkˈɪpəs|Areopagite ˌæɹiˈɑːpəɡˌaɪt|Areopagus ˌæɹiˈɑːpəɡəs|Aretas ˈæɹɪɾəs
Aristarchus ˌæɹɪstˈɑːɹkəs|Aristobulus əɹˌɪstəbjˈuːləs|Artemas ˈɑːɹɾɪməs|Assos ˈæsɑːs|Asyncritus əsˈɪŋkɹɪɾəs|Attalia ˌæɾəlˈaɪə|Azotus əzˈoʊɾəs|Barsabbas bɑːɹsˈæbəs
Belial bˈiːliəl|Beor bˈiːɔːɹ|Bereans bəɹˈiːənz|Berechiah bˌɛɹɪkˈaɪə|Bernice bɚnˈaɪsi|Bethsaida bɛθsˈeɪɪdə|Cappadocia kˌæpədˈoʊʃə|Cenchrea sˈɛŋkɹiə
Chaldeans kældˈiːənz|Chios kˈaɪɑːs|Chuza kjˈuːzə|Cnidus nˈaɪdəs|Colossae kəlˈɑːsi|Cosam kˈoʊsəm|Cos kˈɑːs|Crescens kɹˈɛsənz|Cretans kɹˈiːtənz|Cypriot sˈɪpɹiət|Cyrenians saɪɹˈiːniənz
Dalmanutha dˌælmənjˈuːθə|Demas dˈiːməs|Derbe dˈɜːbi|Diotrephes daɪˈɑːtɹəfˌiːz|Dorcas dˈɔːɹkəs|Elamites ˈiːləmˌaɪts|Elisha ᵻlˈaɪʃə|Elmadam ɛlmˈeɪdəm|Elymas ˈɛlɪməs
Epaphras ˈɛpəfɹəs|Epenetus ᵻpˈiːnɪɾəs|Epicurean ˌɛpɪkjʊɹˈiːən|Ephesians ᵻfˈiːʒənz|Eubulus juːbjˈuːləs|Fortunatus fˌɔːɹtʃənˈeɪɾəs|Gabbatha ɡˈæbəθə|Galatia ɡəlˈeɪʃə|Galatians ɡəlˈeɪʃənz
Hamor hˈeɪmɔːɹ|Haran hˈɛɹən|Hermas hˈɜːməs|Hermogenes hɚmˈɑːdʒənˌiːz|Herodion hɪɹˈoʊdiən|Hosea hoʊzˈeɪə|Hymenaeus hˌaɪmənˈiːəs|Illyricum ɪlˈɪɹɪkəm|Immanuel ɪmˈænjuəl
Iscariot ɪskˈæɹiət|Issachar ˈɪsəkˌɑːɹ|Jambres dʒˈæmbɹiːz|Jannes dʒˈæniːz|Kidron kˈɪdɹən|Laodicea leɪˌɑːdɪsˈiːə|Laodiceans leɪˌɑːdɪsˈiːənz|Lasea leɪsˈiːə
Lycaonian lˌɪkeɪˈoʊniən|Lycia lˈɪʃə|Lysias lˈɪsiəs|Lucius lˈuːʃəs|Magog mˈeɪɡɑːɡ|Manaen mˈæniən|Matthat mˈæθæt|Miletus maɪlˈiːɾəs|Mitylene mˌɪɾəlˈiːni|Mnason nˈeɪsən|Molech mˈoʊlɛk|Mysia mˈɪʃə
Nahor nˈeɪhɔːɹ|Nazarenes nˈæzɚɹˌiːnz|Neapolis niːˈæpəlɪs|Nereus nˈɪɹiəs|Nicolaitans nˌɪkəlˈeɪətənz|Nicopolis nɪkˈɑːpəlɪs|Olympas oʊlˈɪmpəs|Pamphylia pæmfˈɪliə|Paphos pˈeɪfɑːs
Patara pˈæɾəɹə|Patrobas pˈætɹəbəs|Pergamum pˈɜːɡəməm|Persis pˈɜːsɪs|Philetus fɪlˈiːɾəs|Philologus fɪlˈɑːləɡəs|Phoenicia fənˈiːʃə|Phrygia fɹˈɪdʒiə|Phygelus faɪdʒˈɛləs|Pontus pˈɑːntəs|Porcius pˈɔːɹʃəs
Ptolemais tˌɑːləmˈeɪɪs|Publius pˈʌbliəs|Puteoli pjuːtˈiːəlaɪ|Pyrrhus pˈɪɹəs|Ram ɹˈæm|Ramah ɹˈeɪmə|Rephan ɹˈiːfən|Rhegium ɹˈiːdʒiəm|Salamis sˈæləmɪs|Salmone sælmˈoʊni|Samos sˈeɪmɑːs|Sapphira səfˈaɪɹə|Sardis sˈɑːɹdɪs
Sceva sˈiːvə|Scythian sˈɪθiən|Secundus sɪkˈʌndəs|Serug sˈɪɹʌɡ|Sergius sˈɜːdʒiəs|Sidon sˈaɪdən|Silvanus sɪlvˈeɪnəs|Smyrna smˈɜːnə|Sopater sˈoʊpəɾɚ|Sosipater soʊsˈɪpəɾɚ|Sosthenes sˈɑːsθənˌiːz|Stachys stˈeɪkɪs|Stephanas stˈɛfənəs
Syntyche sˈɪntɪki|Syrtis sˈɜːɾɪs|Terah tˈɛɹə|Tertius tˈɜːʃəs|Tertullus tɚtˈʌləs|Theudas θˈuːdəs|Thyatira θˌaɪətˈaɪɹə|Trachonitis tɹˌækənˈaɪɾɪs|Troas tɹˈoʊæs|Trophimus tɹˈɑːfɪməs|Tryphena tɹaɪfˈiːnə|Tryphosa tɹaɪfˈoʊsə
Tychicus tˈɪkɪkəs|Tyrannus tɪɹˈænəs|Urbanus ɚbˈeɪnəs|Zenas zˈiːnəs|Candace kˈændəsi|Colossians kəlˈɑːʃənz|Philemon faɪlˈiːmən|Hebraic hiːbɹˈeɪɪk
""".strip().splitlines():
    for pair in line.split("|"):
        name, sound = pair.strip().split(" ", 1)
        SAY_NT[name] = sound

SAY = {**SAY_NT, **SAY}

if __name__ == "__main__":
    from kokoro_onnx.config import MAX_PHONEME_LENGTH
    from kokoro_onnx.tokenizer import Tokenizer
    T = Tokenizer(); print(len(SAY), 'max', MAX_PHONEME_LENGTH)
    bad = {c for v in SAY.values() for c in v if c not in T.vocab}; print('unknown sounds', bad)
    print({k: v for k, v in SAY.items() if any(c in bad for c in v)})
