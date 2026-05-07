import polyline


def decode_polyline(encoded):
    if not isinstance(encoded, str) or not encoded.strip():
        return []
    return polyline.decode(encoded)

#route_polylines
alangilan_encoded = "{mdsA{v{aVqV}JmA_BkJaFy@_Ag@}CCmFc@qGFm@c@kIMaCDMXZbHp@dERfADbCRhDPRC~Hb@vDPtE`@pC^tBZdCZrDp@tDr@lC^hEZfAJzGz@bDb@lEb@tDjAhDhApB^z_@fEfHjAxCtAbNtHjKxJhJdPfAhB~BdCbAn@jAh@VTnQsBbD]d@jDfCIdTsAtAjCr@vBp@~@lCpBrC}CfBwAzBcA\\jBZvAp@vAp@tAVzALhA@v@eBfAqBvBiJvAj@lJW~@wMxByAeMkBcPiHVc@qGeD_k@oFMwNiDyI}AkVkCwQkAkBMQ@IB"
alangilan_route = polyline.decode(alangilan_encoded)
balagtas_encoded = "}mdsA}v{aV_V{JwAaByL{Gq@aSu@kNIy@z@VlCVfKr@rJ^zXxBfZlEvZjEnEhAli@lGhE~@xQlKpJbI`F|H~DqWCm@tWpFu@hOxBR|Rq@VtUrL{@nDhIzCvB|FaGvBcAbAhEnAdDd@|EqAhAiB|A_KlB??l@lKsNpCyAoLoB}PgHj@[wGoDcC}CgD]{@[aFwDMoBCVdI_Ht@{HqGyEyIdD{VCsAcXaD_P_A??iE}@mCO??aaAkNi`@{F{UcBaVyAgEm@kAk@WGe@g@a@FQt@L^J@RjCXtCd@nGf@rMN~Bv@fAh@`@nDtB`FhDlAt@bSlIj@R"
balagtas_route = polyline.decode(balagtas_encoded)
balete_encoded ="cinsA_c|aVzH{Cv`@{BdkAkFpb@aBrl@gJba@mG~RqC?aMxMxFd@THb@PbCxAbQRnK~@hBxGpDrDdCna@dOnWjL|g@hZpShCtNpI|FrDnOmNxQeIfJaIlI{DnUgBdAlCtXw@`DfHdC~BhDeDzAqAdCmAhApEx@vCv@lFcDlCmHvBeSdCaKSiHl@wQ|BkCsCoVpJaEnHoSgHgLaJ{T}JeKk@}h@y[aX{Keb@eOaD_CuGeE_@}GyBwX_@uANo@Ms@c@Oc@h@F`@"
balete_route = polyline.decode(balete_encoded) 
bauan_encoded = "yndsAqvqaVfBnMuQ`Ac@ePdPe@hI}o@lDyMf^}t@~Qap@tKwYdi@a{@|KcLzNsGvJsHhG_FhFi@~c@uFZhIrMw@rBbEvCjCfDkD~AqAzB_At@rDzArDn@bFsBnA_BbBk[fEqJGwHj@_SpCoCeDsUjKiFlIwE_BiF}B{DcEsBaB"
bauan_route = polyline.decode(bauan_encoded)
capitolio_hospital_encoded = "ez}rAsr}aVb@fSj@P^f@lMtBb@BE_Ly@kIwCcA{JUwFWcAg@}MoOmLP}Z`GeGvHaD`UkAzI}FSxL|GxDzBvJ~IxE|Gz@gEdC}QFa@vG`BdKnBlBl@y@bOvBR`DK`DKvFUdACA~FPvFRrETvBPvBmCJ_COiC}AaDkBcAkC_@_FsMcA?tK_B@wEcC??cAqAmFqJZqArAcL`@sF????L}@EaAaLwAVwCuTuB"
capitolio_hospital_route = polyline.decode(capitolio_hospital_encoded)
gulod_dumantay_encoded = "{q_sAoldbVvD`g@xAtUhFru@~C~g@h@|PfEtUrBElNxP|FZNfCFtELxHp@H`@b@zM`CqApDqChTDvG}E@VpLAh@tEk@pDvIjBlEfDzBnFqFhCgAx@|DzArDn@pEqBjBcBbA{Af@_Gv@uH~@wFj@yBmPiH`@c@yGm@oKzJaAEmFjFIW_FW{F`CsTpBsFT{I}@oJ{C_AgKS"
gulod_dumantay_route = polyline.decode(gulod_dumantay_encoded)
libjo_san_isidro_encoded = "kiyrA_x~aViBrD}@xBKzFqCxDwGrDsJrA{H`AgZtEuGjA}NnLaBEgDeAsF_C}BoDmBeB{Aa@}GHwCsAqKQNzIN|Hn@JTZnNlCwAbDoCpSC|CBpCuEN@dFVfFbFi@dBvFrDnHnCvB~FsFnB_AjAdEnA`Dp@`F{CjCcDtAoGv@sOjBsB_QaHd@a@{Ek@mM[iGjRo@YsF"
libjo_san_isidro_route = polyline.decode(libjo_san_isidro_encoded)
rosario_encoded = r"cbosAitwbVfGb{@h@vB`EnKhClFxBzEtB`EpDfH~Wv_@pB`DpI`]hKhQhBzKvAdFcArD_@vAxFfx@hL|k@lArB`AlD\pChBhFbFvKnBbEbBxFjAvFlCfN`DvPh@pUh@bBpAr@bHp@vHr@XtAiCtJOd@~QhStQdZxQpUzQfRde@bg@zUnT`JtIbEjHxChE|DpHgAnGF|EpB|Af@bBjAr@\fA{EnB{GrBKrCa@lCt@~BdC\p@dBmG|g@zD|BrFj@EhB~C|AsAnBsBpm@jAn`@"
rosario_route = polyline.decode(rosario_encoded)
sta_clara_pier_encoded = r"uh}rAorxaVsJm|@oH\e@eG?yAxFOrMgArAfDlD~ClBcBlDaDnBo@~@vDnAnDh@pEgA~@Kb@|KdIbFnD|@hGSfDwGlCaEhDeLvEkRtHyP~H"
sta_clara_pier_route = polyline.decode(sta_clara_pier_encoded)
tabangao_encoded = r"courAw|{aVW?KuCM_@H}GqIgASeABsCkDgIyGuJAaChCgGe@gDkFkA{BeHeAOiF|EkA@e@y@kBeIgB{@qFlAqBnOo@^so@aPcGt@oDvDmBfCwGzC_LxAcH`A}`@tHyFhDeDzCuFzByFuC}CkDeEsDsK_A_E{@gJSFjCFnERrHd@Td@b@pMvBgAvDwCrSDxHaFGVpFXpErEs@pBvGd@r@zBvFdDxBlCaDvAgA~BeA`AlDzArDp@`FuDhDoKpByOzAsBmPoHf@a@mHOgDW}E[mGnRa@[oEHwIpCiShA}Ci@uV"
tabangao_route = polyline.decode(tabangao_encoded) 
sorosoro_route = "kcjsA_dabV~VgA|C}B~`@FhF_DfStBrAvBzCTbBgBtNHjAvAlDnBjCDfJm@`CJdDPhF?nA?gAdLfBdCzGr@^jChClAi@vAyAbO{@la@pBbc@~i@zHta@zElEpB~l@zG|TnLfQvTpDqZxWbF}@jOvBRbDM~BfUfKQnKw@vDfH~CjChDoDnAmAzBw@~@vCzAhEt@jFuE|Cm[lE{BoP}G^_Eas@mFSqG}Asr@mJqJm@" 
sorosoro_route = polyline.decode(sorosoro_route)

routes = [
    {
        "jeep": "Alangilan",
        "stops": [
            {"name": "Batangas City Grand Terminal", "lat": 13.789867864560934, "lon": 121.06202665079743},
            {"name": "SM Hypermarket Balagtas", "lat": 13.792589183763903, "lon": 121.0712878839884},
            {"name": "BatState - Alangilan", "lat": 13.784328618524068, "lon": 121.07420805281444},
            {"name": "Batangas Provincial Capitol", "lat": 13.76552125045925, "lon": 121.06370593560347},
            {"name": "University of Batangas", "lat": 13.764114492612176, "lon": 121.05893793739635},
            {"name": "Lawas/WalterMart", "lat": 13.762591723140327, "lon": 121.05714222203146},
            {"name": "Citimart Batangas", "lat": 13.756392001744334, "lon": 121.05776337638588},
            {"name": "Bago/New Market", "lat": 13.750139659010395, "lon": 121.0554719605699},
            {"name": "Batangas City Sports Coliseum", "lat": 13.752609530512508, "lon": 121.0524817596728},
            {"name": "BatState - Pablo Borbon", "lat": 13.75539639615592, "lon": 121.05280343980819},
            {"name": "Luma/Old Market", "lat": 13.75739903765477, "lon": 121.05528161231499},
            {"name": "TESDA Regional Training Center", "lat": 13.760080506042835, "lon": 121.063315492315},
            {"name": "LPU Main", "lat": 13.764586888314636, "lon": 121.06464700291954},
            {"name": "Batangas Medical Center", "lat": 13.766846968962986, "lon": 121.06579621832695}, 
            {"name": "Don Ramos, Kumintang Ibaba", "lat": 13.769696145516766, "lon": 121.06547287392736},
        ],
        "color": "#FFD700",
        "polyline": alangilan_route
    },

    {
        "jeep": "Balagtas",
        "stops": [
            {"name": "Batangas City Grand Terminal", "lat": 13.789867864560934, "lon": 121.06202665079743},
            {"name": "SM Hypermarket Balagtas", "lat": 13.792589183763903, "lon": 121.0712878839884},
            {"name": "BatState - Alangilan", "lat": 13.784328618524068, "lon": 121.07420805281444},
            {"name": "Batangas Provincial Capitol", "lat": 13.76552125045925, "lon": 121.06370593560347},
            {"name": "TESDA Regional Training Center", "lat": 13.760080506042835, "lon": 121.063315492315},
            {"name": "Citimart Batangas", "lat": 13.756392001744334, "lon": 121.05776337638588},
            {"name": "Plaza Mabini", "lat": 13.755662552691648, "lon": 121.05845235759658},
            {"name": "Bago/New Market", "lat": 13.750139659010395, "lon": 121.0554719605699},
            {"name": "Batangas City Sports Coliseum", "lat": 13.752609530512508, "lon": 121.0524817596728},
            {"name": "BatState - Pablo Borbon", "lat": 13.75539639615592, "lon": 121.05280343980819},
            {"name": "Batangas City Integrated High School", "lat": 13.755818623338172, "lon": 121.05542526254007},
            {"name": "Luma/Old Market", "lat": 13.75739903765477, "lon": 121.05528161231499},
            {"name": "Bay City Mall", "lat": 13.758681100645356, "lon": 121.05691788090786},
            {"name": "Lawas/WalterMart", "lat": 13.762591723140327, "lon": 121.05714222203146},
            {"name": "University of Batangas", "lat": 13.764114492612176, "lon": 121.05893793739635},
            {"name": "LPU Main", "lat": 13.764586888314636, "lon": 121.06464700291954},
            {"name": "Batangas Medical Center", "lat": 13.766846968962986, "lon": 121.06579621832695},
            {"name": "Don Ramos, Kumintang Ibaba", "lat": 13.769696145516766, "lon": 121.06547287392736},
        ],
        "color": "#FFEA00",
        "polyline": balagtas_route
    },

    {
        "jeep": "Balete",
        "stops": [
            {"name": "Batangas City Grand Terminal", "lat": 13.789867864560934, "lon": 121.06202665079743},
            {"name": "Diversion Road Intersection, Bolbok", "lat": 13.771344682503912, "lon": 121.05102169047868},
            {"name": "Lawas/WalterMart", "lat": 13.762591723140327, "lon": 121.05714222203146},
            {"name": "Bay City Mall", "lat": 13.758681100645356, "lon": 121.05691788090786},
            {"name": "Citimart Batangas", "lat": 13.756392001744334, "lon": 121.05776337638588},
            {"name": "Bago/New Market", "lat": 13.750139659010395, "lon": 121.0554719605699},
            {"name": "Batangas City Sports Coliseum", "lat": 13.752609530512508, "lon": 121.0524817596728},
            {"name": "BatState - Pablo Borbon", "lat": 13.75539639615592, "lon": 121.05280343980819},
        ],
        "color": "#F61A1A",
        "polyline": balete_route
    },

    {
        "jeep": "Bauan",
        "stops": [
            {"name": "Diversion Road Intersection, Bolbok", "lat": 13.771344682503912, "lon": 121.05102169047868},
            {"name": "Lawas/WalterMart", "lat": 13.762591723140327, "lon": 121.05714222203146},
            {"name": "Citimart Batangas", "lat": 13.756392001744334, "lon": 121.05776337638588},
            {"name": "Bago/New Market", "lat": 13.750139659010395, "lon": 121.0554719605699},
            {"name": "Batangas Provincial Sports", "lat": 13.775616433843002, "lon": 121.0448054162799},
            {"name": "BatState - Pablo Borbon", "lat": 13.75539639615592, "lon": 121.05280343980819},
            {"name": "Waltermart San Pascual", "lat": 13.788067851406446, "lon": 121.02061264568744},
            {"name": "Bauan Colleges", "lat": 13.792392039936164, "lon": 121.01004199674617},
        ],
        "color": "#0000FF",
        "polyline": bauan_route
    },

    {
        "jeep": "Capitolio / Hospital",
        "stops": [
            {"name": "SM Batangas", "lat": 13.755111630906686, "lon": 121.06883231310914},
            {"name": "Total Gulod", "lat": 13.761136155173599, "lon": 121.07386640886386},
            {"name": "LPU Riverside", "lat": 13.763039411671942, "lon": 121.07300738267229}, 
            {"name": "STI College Batangas", "lat": 13.770807441342221, "lon": 121.06536386946172},
            {"name": "Don Ramos, Kumintang Ibaba", "lat": 13.769696145516766, "lon": 121.06547287392736},
            {"name": "Batangas Provincial Capitol", "lat": 13.76552125045925, "lon": 121.06370593560347},
            {"name": "LPU Main", "lat": 13.764586888314636, "lon": 121.06464700291954},
            {"name": "Citimart Batangas", "lat": 13.756392001744334, "lon": 121.05776337638588},
            {"name": "Batangas City Integrated High School", "lat": 13.755818623338172, "lon": 121.05542526254007},
            {"name": "Luma/Old Market", "lat": 13.75739903765477, "lon": 121.05528161231499},
            {"name": "Bay City Mall", "lat": 13.758681100645356, "lon": 121.05691788090786},
            {"name": "Lawas/WalterMart", "lat": 13.762591723140327, "lon": 121.05714222203146},
            {"name": "University of Batangas", "lat": 13.764114492612176, "lon": 121.05893793739635},
            {"name": "Batangas Medical Center", "lat": 13.766846968962986, "lon": 121.06579621832695},
        ],
        "color": "#FFFCFF",
        "polyline": capitolio_hospital_route
    },

    {
        "jeep": "Gulod / Dumantay",
        "stops": [
            {"name": "Total Gulod", "lat": 13.761136155173599, "lon": 121.07386640886386},
            {"name": "SM Batangas", "lat": 13.755111630906686, "lon": 121.06883231310914},
            {"name": "Plaza Mabini", "lat": 13.755662552691648, "lon": 121.05845235759658},
            {"name": "Bago/New Market", "lat": 13.750139659010395, "lon": 121.0554719605699},
            {"name": "Batangas City Sports Coliseum", "lat": 13.752609530512508, "lon": 121.0524817596728},
            {"name": "BatState - Pablo Borbon", "lat": 13.75539639615592, "lon": 121.05280343980819},
            {"name": "Luma/Old Market", "lat": 13.75739903765477, "lon": 121.05528161231499},
            {"name": "Citimart Batangas", "lat": 13.756392001744334, "lon": 121.05776337638588},
        ],
        "color": "#FF7700",
        "polyline": gulod_dumantay_route
    },

    {
        "jeep": "Libjo / San Isidro",
        "stops": [
            {"name": "Libjo Talipapa", "lat": 13.744463701057722, "lon": 121.07020284108391},
            {"name": "SM Batangas", "lat": 13.755111630906686, "lon": 121.06883231310914},
            {"name": "Plaza Mabini", "lat": 13.755662552691648, "lon": 121.05845235759658},
            {"name": "Bago/New Market", "lat": 13.750139659010395, "lon": 121.0554719605699},
            {"name": "Batangas City Sports Coliseum", "lat": 13.752609530512508, "lon": 121.0524817596728},
            {"name": "BatState - Pablo Borbon", "lat": 13.75539639615592, "lon": 121.05280343980819},
            {"name": "Luma/Old Market", "lat": 13.75739903765477, "lon": 121.05528161231499},
        ], 
        "color": "#0A8D33",
        "polyline": libjo_san_isidro_route
    },

    {
        "jeep": "Rosario",
        "stops": [
            {"name": "Rosario Town Proper", "lat": 13.84503433763486, "lon": 121.2040856914815},
            {"name": "Ibaan Municipal Hall", "lat": 13.818598307011943, "lon": 121.13192673052471},
            {"name": "SM Hypermarket Balagtas", "lat": 13.792589183763903, "lon": 121.0712878839884},
        ],
        "color": "#C90F0F",
        "polyline": rosario_route
    },

    {
        "jeep": "Sorosoro",
        "stops": [
            {"name": "SM Hypermarket Balagtas", "lat": 13.792589183763903, "lon": 121.0712878839884},
            {"name": "BatState - Alangilan", "lat": 13.784328618524068, "lon": 121.07420805281444},
            {"name": "Batangas Provincial Capitol", "lat": 13.76552125045925, "lon": 121.06370593560347},
            {"name": "LPU Main", "lat": 13.764586888314636, "lon": 121.06464700291954},
            {"name": "TESDA Regional Training Center", "lat": 13.760080506042835, "lon": 121.063315492315},
            {"name": "Bay City Mall", "lat": 13.758681100645356, "lon": 121.05691788090786},
            {"name": "Citimart Batangas", "lat": 13.756392001744334, "lon": 121.05776337638588},
            {"name": "Bago/New Market", "lat": 13.750139659010395, "lon": 121.0554719605699},
            {"name": "Batangas City Sports Coliseum", "lat": 13.752609530512508, "lon": 121.0524817596728},
            {"name": "BatState - Pablo Borbon", "lat": 13.75539639615592, "lon": 121.05280343980819},
            {"name": "Luma/Old Market", "lat": 13.75739903765477, "lon": 121.05528161231499},
        ],
        "color": "#EC5151",
        "polyline": sorosoro_route
    },

    {
        "jeep": "Sta. Clara / Pier",
        "stops": [
            {"name": "Port of Batangas", "lat": 13.75387958202622, "lon": 121.04482650908852},
            {"name": "BatState - Pablo Borbon", "lat": 13.75539639615592, "lon": 121.05280343980819},
            {"name": "Luma/Old Market", "lat": 13.75739903765477, "lon": 121.05528161231499},
            {"name": "Bago/New Market", "lat": 13.750139659010395, "lon": 121.0554719605699},
        ],
        "color": "#E8D102",
        "polyline": sta_clara_pier_route
    },

    {
        "jeep": "Tabangao",
        "stops": [
            {"name": "SM Batangas", "lat": 13.755111630906686, "lon": 121.06883231310914},
            {"name": "Plaza Mabini", "lat": 13.755662552691648, "lon": 121.05845235759658},
            {"name": "Bago/New Market", "lat": 13.750139659010395, "lon": 121.0554719605699},
            {"name": "Batangas City Sports Coliseum", "lat": 13.752609530512508, "lon": 121.0524817596728},
            {"name": "BatState - Pablo Borbon", "lat": 13.75539639615592, "lon": 121.05280343980819},
            {"name": "Batangas City Integrated High School", "lat": 13.755818623338172, "lon": 121.05542526254007},
            {"name": "Luma/Old Market", "lat": 13.75739903765477, "lon": 121.05528161231499},
        ],
        "color": "#235C0B",
        "polyline": tabangao_route
    }
]