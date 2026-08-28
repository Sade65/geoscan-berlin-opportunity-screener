from pathlib import Path
import pandas as pd

PHYSICAL_RANKING_PATH = Path('data/processed/candidate_physical_ranking.csv')
OUTPUT_PATH = Path('data/processed/commercial_shortlist.csv')

COMMERCIAL_RESEARCH = [
    {
        'pilot_site': 'HELIOS Klinikum Berlin Buch',
        'account': 'Helios Kliniken GmbH',
        'owner_operator_note': 'Private hospital operator; Helios is part of Fresenius.',
        'trigger_score': 5,
        'why_now': 'Active four-storey ~4,200 m² extension directly connected to the existing hospital, with new operating areas, maternity functions and technical space; the project also changes functions in the existing main building.',
        'trigger_source': 'https://www.helios-gesundheit.de/standorte-angebote/kliniken/berlin-buch/news/2025/erweiterungsbau-setzt-neue-massstaebe-fuer-geburtshilfe-und-op-medizin/',
        'portfolio_score': 5,
        'portfolio_hypothesis': 'Very high replication potential: Helios operates 80+ clinics in Germany, so a repeatable existing-conditions workflow could have group-wide relevance.',
        'portfolio_source': 'https://www.helios-gesundheit.de/unternehmen/ueber-helios/organisation/netzwerk/',
        'access_score': 4,
        'accessibility_basis': 'Private operator with clearly identifiable local and group management; exact procurement route/framework suppliers unknown.',
        'pilot_hypothesis': 'Capture/model a bounded interface between the new extension and existing hospital, or one existing clinical/technical area due for modification.',
        'classification': 'Low-hanging-fruit hypothesis',
        'confidence': 'High',
        'key_unknown': 'Whether Helios already has a national Scan-to-BIM / surveying framework supplier and whether projects are procured centrally.',
    },
    {
        'pilot_site': 'Mall of Berlin',
        'account': 'HGHI Holding GmbH',
        'owner_operator_note': 'HGHI is the commercial real-estate developer/manager associated with the Mall of Berlin.',
        'trigger_score': 5,
        'why_now': 'The centre is in an extensive repositioning process with investments, store mergers, dismantling of smaller units and creation of new retail layouts.',
        'trigger_source': 'https://www.mallofberlin.de/center-info/die-mall-of-berlin-erfindet-sich-neu',
        'portfolio_score': 4,
        'portfolio_hypothesis': 'High replication potential: HGHI reports 35 completed projects and more than 1,000,000 m² of real-estate experience.',
        'portfolio_source': 'https://www.hghi.de/',
        'access_score': 4,
        'accessibility_basis': 'Private owner-managed commercial real-estate environment with a clear operator/manager; exact survey procurement route unknown.',
        'pilot_hypothesis': 'Scan one floor or tenant-consolidation zone undergoing fit-out and create an updated existing-condition BIM baseline.',
        'classification': 'Low-hanging-fruit hypothesis',
        'confidence': 'High',
        'key_unknown': 'Whether HGHI already maintains current BIM/as-built models and whether surveys are commissioned by HGHI, tenants or designers.',
    },
    {
        'pilot_site': 'Vivantes Klinikum - Neukölln',
        'account': 'Vivantes – Netzwerk für Gesundheit GmbH',
        'owner_operator_note': 'Vivantes operates a Berlin-wide healthcare network including nine hospitals.',
        'trigger_score': 5,
        'why_now': 'Major campus transformation is active: new emergency and diagnostic facilities, a 16-theatre central OR complex and phased refurbishment of the existing main building.',
        'trigger_source': 'https://www.vivantes.de/gesundheitsnetzwerk/krankenhaeuser/klinikum-neukoelln/wir-bauen-fuer-sie/',
        'portfolio_score': 5,
        'portfolio_hypothesis': 'Very high: Vivantes operates nine hospitals plus a wider network of medical facilities and centralized Bau/Liegenschaften and FM functions.',
        'portfolio_source': 'https://www.vivantes.de/gesundheitsnetzwerk/',
        'access_score': 3,
        'accessibility_basis': 'Large institutional/public-health operator with centralized functions; likely more formal procurement than a private mall or hospital group.',
        'pilot_hypothesis': 'Existing-condition capture for a defined section of the main building before phased refurbishment, especially an MEP-heavy clinical area.',
        'classification': 'Strong opportunity – validate access',
        'confidence': 'High',
        'key_unknown': 'Existing BIM/reality-capture framework contracts and how survey packages are procured.',
    },
    {
        'pilot_site': 'Charité Campus Virchow Klinikum',
        'account': 'Charité – Universitätsmedizin Berlin',
        'owner_operator_note': 'Large public university medical organization with multiple Berlin campuses.',
        'trigger_score': 5,
        'why_now': 'The €521m DHZC project is a major active redevelopment at Campus Virchow. The Scan-to-BIM hypothesis concerns existing-building interfaces and subsequent renovation, not the BIM-designed new building itself.',
        'trigger_source': 'https://www.dhzc.charite.de/dhzc-neubau/',
        'portfolio_score': 5,
        'portfolio_hypothesis': 'Very high: multiple major campuses and a substantial healthcare estate offer strong pilot-to-portfolio potential.',
        'portfolio_source': 'https://nachhaltigkeit.charite.de/',
        'access_score': 2,
        'accessibility_basis': 'Public university hospital with centralized procurement; likely formal/tender-heavy supplier access.',
        'pilot_hypothesis': 'Capture a bounded existing-building or campus-interface package linked to the redevelopment programme.',
        'classification': 'Strategic account',
        'confidence': 'High',
        'key_unknown': 'Current surveying/BIM framework suppliers and whether a small pilot can be procured outside existing frameworks.',
    },
    {
        'pilot_site': 'Technische Universität Berlin',
        'account': 'Technische Universität Berlin',
        'owner_operator_note': 'Large public university estate with a highly complex, multi-building campus.',
        'trigger_score': 5,
        'why_now': 'The TU main building was closed in May 2026 because of building and fire-safety deficiencies; TU publicly cites €2.4bn in total renovation need.',
        'trigger_source': 'https://www.tu.berlin/news/pressemitteilung/tu-berlin-reagiert-mit-sofortigem-krisenmanagement-auf-schliessung-des-hauptgebaeudes',
        'portfolio_score': 4,
        'portfolio_hypothesis': 'High: a large multi-building university estate with recurring refurbishment needs, though replication is concentrated within one institutional estate.',
        'portfolio_source': 'https://www.tu.berlin/',
        'access_score': 2,
        'accessibility_basis': 'Public university / state-linked construction environment; procurement and responsibility across TU and Berlin authorities may be complex.',
        'pilot_hypothesis': 'Existing-condition model for one bounded renovation package or legacy building section where documentation risk is high.',
        'classification': 'Strategic account',
        'confidence': 'High',
        'key_unknown': 'Who would procure reality capture for the estate and what BIM/survey documentation already exists.',
    },
    {
        'pilot_site': 'Campus Berlin-Buch',
        'account': 'Campus Berlin-Buch GmbH',
        'owner_operator_note': 'Campus operator/developer for a research and biotech location with laboratories, research institutes and companies.',
        'trigger_score': 4,
        'why_now': 'The wider Berlin-Buch location has substantial planned growth and investment; expansion is focused on research, laboratory and biotech capacity.',
        'trigger_source': 'https://www.campusberlinbuch.de/',
        'portfolio_score': 4,
        'portfolio_hypothesis': 'High: the BiotechPark contains 70+ companies and the location combines research, laboratories and clinical uses, creating multiple technically similar follow-on opportunities.',
        'portfolio_source': 'https://www.campusberlinbuch.de/',
        'access_score': 3,
        'accessibility_basis': 'Identifiable GmbH campus operator but with strong public-sector involvement; likely more accessible than a university authority but not as direct as a purely private commercial owner.',
        'pilot_hypothesis': 'Capture an existing laboratory/research building undergoing retrofit, tenant change or technical modification.',
        'classification': 'Strong opportunity – validate access',
        'confidence': 'Medium',
        'key_unknown': 'Which party owns/procures survey work for individual buildings and whether current projects involve existing-building retrofit.',
    },
    {
        'pilot_site': 'Olympiastadion Berlin',
        'account': 'Olympiastadion Berlin GmbH',
        'owner_operator_note': 'Olympiastadion Berlin GmbH operates the stadium; Land Berlin is the sole shareholder.',
        'trigger_score': 4,
        'why_now': 'Recent building modifications include NFL-related changes, while renovation of natural-stone elements and Marathon-tower facades continues.',
        'trigger_source': 'https://olympiastadion.berlin/wp-content/uploads/2026/06/2025-lagebericht.pdf',
        'portfolio_score': 1,
        'portfolio_hypothesis': 'Low direct portfolio replication because the stadium is largely a unique asset, but it has unusually high lighthouse/reference value.',
        'portfolio_source': 'https://olympiastadion.berlin/de/unternehmen/',
        'access_score': 2,
        'accessibility_basis': 'Clear operating company but Land Berlin ownership implies public procurement/procurement constraints may matter.',
        'pilot_hypothesis': 'Bounded heritage-sensitive refurbishment package such as a back-of-house or Marathon-tower area rather than the whole site.',
        'classification': 'Lighthouse / reference opportunity',
        'confidence': 'Medium',
        'key_unknown': 'Existing BIM/as-built quality after prior modernization and the route used to procure reality-capture services.',
    },
    {
        'pilot_site': 'Deutsches Technikmuseum',
        'account': 'BIM Berliner Immobilienmanagement GmbH',
        'owner_operator_note': 'Museum operated by Stiftung Deutsches Technikmuseum Berlin; BIM acts as Berlin public real-estate manager and is leading the new entrance-building planning process.',
        'trigger_score': 4,
        'why_now': 'A new museum entrance building is in active planning; BIM has awarded the general-planning contract, creating interfaces with the historic existing museum ensemble.',
        'trigger_source': 'https://technikmuseum.berlin/pressemitteilung/tor-zur-technik/',
        'portfolio_score': 5,
        'portfolio_hypothesis': 'Very high if BIM is treated as the strategic account: BIM states that it is responsible for more than 5,000 Berlin buildings and properties.',
        'portfolio_source': 'https://technikmuseum.berlin/pressemitteilung/tor-zur-technik/',
        'access_score': 2,
        'accessibility_basis': 'Extremely attractive public-estate account but likely formal public procurement and incumbent supplier/framework complexity.',
        'pilot_hypothesis': 'Existing-condition model around the interface between historic museum buildings and the planned new entrance/modernization work.',
        'classification': 'Strategic account',
        'confidence': 'High',
        'key_unknown': 'Whether BIM already has framework contracts/specifications for laser scanning and Scan-to-BIM services.',
    },
]


def physical_score_from_index(value):
    if pd.isna(value):
        return None
    if value >= 80:
        return 5
    if value >= 65:
        return 4
    if value >= 50:
        return 3
    if value >= 35:
        return 2
    if value >= 20:
        return 1
    return 0


def main():
    physical = pd.read_csv(PHYSICAL_RANKING_PATH)
    research = pd.DataFrame(COMMERCIAL_RESEARCH)

    shortlist = research.merge(
        physical[['name', 'physical_complexity_index', 'asset_archetype']],
        left_on='pilot_site',
        right_on='name',
        how='left',
    )

    shortlist['physical_score'] = shortlist['physical_complexity_index'].apply(
        physical_score_from_index
    )

    shortlist['value_score_15'] = (
        shortlist['physical_score']
        + shortlist['trigger_score']
        + shortlist['portfolio_score']
    )

    shortlist['screening_total_20'] = (
        shortlist['value_score_15']
        + shortlist['access_score']
    )

    shortlist = shortlist.sort_values(
        ['value_score_15', 'access_score'],
        ascending=[False, False],
    ).drop(columns=['name'])

    columns = [
        'account', 'pilot_site', 'asset_archetype',
        'physical_complexity_index', 'physical_score',
        'trigger_score', 'portfolio_score', 'access_score',
        'value_score_15', 'screening_total_20', 'classification',
        'owner_operator_note', 'why_now', 'portfolio_hypothesis',
        'accessibility_basis', 'pilot_hypothesis', 'confidence',
        'key_unknown', 'trigger_source', 'portfolio_source',
    ]

    shortlist = shortlist[columns]

    print('\n--- COMMERCIAL SHORTLIST ---')
    print(
        shortlist[
            [
                'account', 'pilot_site', 'physical_score',
                'trigger_score', 'portfolio_score', 'access_score',
                'value_score_15', 'classification',
            ]
        ].to_string(index=False)
    )

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    shortlist.to_csv(OUTPUT_PATH, index=False)
    print(f'\nSaved: {OUTPUT_PATH}')


if __name__ == '__main__':
    main()
