import pandas as pd
import os

srcDir = 'C:/Users/Maker/Desktop/knigi/eprints2/eprints'
tarPath = 'C:/Users/Maker/Desktop/knigi/'

types = [
    'Publications',
    'Performances',
    'Theses',
    'Patents',
    'Projects',
    'Other',
]

typesMap = {
   'Publications': [
       'article',
       'book_section',
       'monograph',
       'conference_item',
       'book',
   ],
   'Performances': [
       'performance',
       'composition',
       'image',
       'video',
       'audio',
       'artefact',
       'show_exhibition',
   ],
   'Theses': ['Thesis'],
   'Patents': ['Patent'],
   'Projects': ['Project'],
   'Other': [
       'experiment',
       'teaching_resource',
       'other',
       'dataset',
   ]
}

collectionIdsMap = {
    'Publications': '123456789/23',
    'Performances': '123456789/25',
    'Theses': '123456789/24',
    'Patents': '123456789/30',
    'Projects': '123456789/29',
    'Other': '',
}

coarTypes = {
    'Publications': {
        'dc.type:Genre': {
            'article': 'text::journal::journal article::publication-coar-types:c_6501::600',
            'book_section': 'text::book::book part::publication-coar-types:c_3248::600',
            'monograph': 'text::monograph::publication-coar-types:c_0002::600',
            'conference_item': 'text::conference output::publication-coar-types:c_c94f::600',
            'book': 'text::book::publication-coar-types:c_2f33::600',
        }
    },
    'Theses': {
        'dc.type:Thesis type': {
            'diploma': 'thesis::bachelor thesis::thesis-coar-types:c_7a1f::600',
            'doctoral': 'thesis::doctoral thesis::thesis-coar-types:c_db06::600',
            'masters': 'thesis::master thesis::thesis-coar-types:c_bdcc::600',
        }
    }
}

fieldsMap = {
    'Publications': {
        'dc.city': '',
        'Genre': 'Genre',
        'Thesis type': 'Thesis type',
        'dc.contributor.author': 'Authors',
        'dc.contributor.editor': '',
        'dc.country': '',
        'dc.date.accessioned': '',
        'dc.date.available': '',
        'dc.date.issued': 'Date Issued',
        'dc.description.abstract': 'Abstract',
        'dc.description.provenance[en]': '',
        'dc.fieldofresearch': '',
        'dc.identifier.doi': 'DOI',
        'dc.identifier.isbn': 'ISBN',
        'dc.identifier.uri': '',
        'dc.impactfactor.scopus': '',
        'dc.impactfactor.wos': '',
        'dc.ispublished.scopus': '',
        'dc.ispublished.wos': '',
        'dc.language.iso': '',
        'dc.publisher': 'Publisher',
        'dc.quartile.scopus': '',
        'dc.quartile.wos': '',
        'dc.relation.ispartof': '',
        'dc.relation.issn': 'ISSN',
        'dc.relation.journal': 'Journal or publication title',
        'dc.subject': '',
        'dc.title': 'Title',
        'dc.title[en]': '',
        'dc.type': '',
        'dspace.entity.type': '',
        'oaire.citation.issue': 'Number',
        'oaire.citation.volume': 'Volume',
        'oairecerif.author.affiliation': '',
        'oairecerif.editor.affiliation': '',
    },
    'Performances': {
        'Genre': 'Genre',
        'Thesis type': 'Thesis type',
        'crisevent.organizerou': '',
        'dc.date.accessioned': '',
        'dc.date.available': '',
        'dc.description.provenance[en]': '',
        'dc.identifier.uri': '',
        'dc.title': 'Title',
        'dc.type': '',
        'dspace.entity.type': '',
        'oairecerif.acronym': '',
        'oairecerif.event.country': '',
        'oairecerif.event.endDate': '',
        'oairecerif.event.place': '',
        'oairecerif.event.startDate': '',
    },
    'Theses': {
        'Genre': 'Genre',
        'Thesis type': 'Thesis type',
        'dc.affiliation': '',
        'dc.city': '',
        'dc.contributor.author': 'Authors',
        'dc.country': '',
        'dc.date.accessioned': '',
        'dc.date.available': '',
        'dc.date.issued': 'Date Issued',
        'dc.description.provenance[en]': '',
        'dc.fieldofresearch': '',
        'dc.identifier.doi': 'DOI',
        'dc.identifier.uri': '',
        'dc.relation.journal': 'Journal or publication title',
        'dc.title': 'Title',
        'dc.type': '',
        'dspace.entity.type': '',
        'oaire.citation.issue': 'Number',
        'oaire.citation.volume': 'Volume',
        'oairecerif.author.affiliation': '',
    },
    'Patents': {
        'Genre': 'Genre',
        'Thesis type': 'Thesis type',
        'dc.contributor.author': 'Authors',
        'dc.date.accessioned': '',
        'dc.date.available': '',
        'dc.description.abstract': 'Abstract',
        'dc.description.provenance[en]': '',
        'dc.identifier.uri': '',
        'dc.title': 'Title',
        'dc.type': '',
        'dcterms.dateAccepted': '',
        'dspace.entity.type': '',
        'oairecerif.author.affiliation': '',
    },
    'Projects': {
        'Genre': 'Genre',
        'Thesis type': 'Thesis type',
        'crispj.coordinator': '',
        'crispj.investigator': '',
        'crispj.openaireid': '',
        'datacite.subject.fos': 'Subject',
        'dc.date.accessioned': '',
        'dc.date.available': '',
        'dc.description.abstract': 'Abstract',
        'dc.description.provenance[en]': '',
        'dc.identifier.uri': '',
        'dc.title': 'Title',
        'dc.type': '',
        'dspace.entity.type': '',
        'oairecerif.acronym': '',
        'oairecerif.project.endDate': '',
        'oairecerif.project.startDate': '',
    },
    'Other': {
        'Abstract': 'Abstract',
        'Authors': 'Authors',
        'Date Issued': 'Date Issued',
        'Genre': 'Genre',
        'Title': 'Title',
        'ISBN': 'ISBN',
        'ISSN': 'ISSN',
        'DOI': 'DOI',
        'Volume': 'Volume',
        'Number': 'Number',
        'Page Range': 'Page Range',
        'Impact factor': 'Impact factor',
        'Impact factor value': 'Impact factor value',
        'Journal or publication title': 'Journal or publication title',
        'Publisher': 'Publisher',
        'Funders': 'Funders',
        'Event title': 'Event title',
        'Event type': 'Event type',
        'Event location': 'Event location',
        'Event dates': 'Event dates',
        'Thesis type': 'Thesis type',
        'Identification number': 'Identification number',
        'Subject': 'Subject',
    }
}

filenames = [
    "Art Academy",
    "Faculty of Agriculture",
    "Faculty of Computer Science",
    "Faculty of Economics",
    "Faculty of Educational Science",
    "Faculty of Electrical Engineering",
    "Faculty of Law",
    "Faculty of Mechanical Engineering",
    "Faculty of Medical Science",
    "Faculty of Music Art",
    "Faculty of Natural and Technical Sciences",
    "Faculty of Philology",
    "Faculty of Technology",
    "Faculty of Tourism and Business Logistics",
    "Military Academy",
    "UGD Centers and Institutes",
]

affiliations = {
    "Art Academy": "",
    "Faculty of Agriculture": "Faculty of Agriculture",
    "Faculty of Computer Science": "Faculty of Informatics",
    "Faculty of Economics": "Faculty of Economics",
    "Faculty of Educational Science": "Faculty of Educational Sciences",
    "Faculty of Electrical Engineering": "Faculty of Electrical Engineering",
    "Faculty of Law": "Faculty of Law",
    "Faculty of Mechanical Engineering": "Faculty of Mechanical Engineering",
    "Faculty of Medical Science": "Faculty of Medical Sciences",
    "Faculty of Music Art": "",
    "Faculty of Natural and Technical Sciences": "Faculty of Natural and Technical Sciences",
    "Faculty of Philology": "Faculty of Philology",
    "Faculty of Technology": "",
    "Faculty of Tourism and Business Logistics": "Faculty of Tourism and Business Logistics",
    "Military Academy": "Military Academy “General Mihailo Apostolski”",
    "UGD Centers and Institutes": "",
}

subjects = {
    "VS": "Agricultural sciences::Agriculture, Forestry, and Fisheries::Veterinary science::4.03.00::600",
    "AB": "Agricultural sciences::Animal and Dairy science::Agricultural biotechnology::4.04.00::600",
    "AFF": "Medical and Health sciences::Agriculture, Forestry, and Fisheries::4.01.00::600",
    "ADS": "Medical and Health sciences::Animal and Dairy science::4.02.00::600",
    "OAS": "Medical and Health sciences::Other agricultural sciences::4.05.00::600",
    "CHE": "Engineering and technology::Chemical engineering::2.04.00::600",
    "CE": "Natural sciences::Engineering and technology::Civil engineering::2.01.00::600",
    "EE": "Natural sciences::Civil engineering::Electrical engineering, Electronic engineering, Information engineering::2.02.00::600",
    "ENVB": "Engineering and technology::Environmental biotechnology::2.08.00::600",
    "ENVE": "Engineering and technology::Environmental engineering::2.07.00::600",
    "IB": "Engineering and technology::Industrial biotechnology::2.09.00::600",
    "MATE": "Engineering and technology::Materials engineering::Materials engineering::2.05.01::600",
    "ME": "Engineering and technology::Mechanical engineering::Mechanical engineering::2.03.01::600",
    "MEDE": "Engineering and technology::Medical engineering::Medical engineering::2.06.01::600",
    "NT": "Engineering and technology::Nano-technology::2.10.00::600",
    "OET": "Engineering and technology::Other engineering and technologies::2.11.00::600",
    "ART": "Humanities::Arts (arts, history of arts, performing arts, music)::6.04.00::600",
    "HA": "Humanities::History and Archaeology::6.01.00::600",
    "LL": "Humanities::Languages and Literature::6.02.00::600",
    "OH": "Humanities::Other humanities::6.05.00::600",
    "PER": "Humanities::Philosophy, Ethics and Religion::6.03.00::600",
    "OMS": "Medical and Health sciences::Other medical sciences::3.05.00::600",
    "BM": "Medical and Health sciences::Basic medicine::3.01.00::600",
    "CM": "Medical and Health sciences::Clinical medicine::3.02.00::600",
    "HB": "Medical and Health sciences::Medical biotechnology::Health-related biotechnology::3.04.01::600",
    "HS": "Medical and Health sciences::Health sciences::3.03.00::600",
    "BS": "Natural sciences::Biological sciences::1.06.00::600",
    "CHS": "Natural sciences::Chemical sciences::1.04.00::600",
    "CIS": "Natural sciences::Computer and information sciences::1.02.00::600",
    "EES": "Natural sciences::Earth and related Environmental sciences::1.05.00::600",
    "MA": "Natural sciences::Matematics::1.01.00::600",
    "ONS": "Natural sciences::Other natural sciences::1.07.00::600",
    "PS": "Natural sciences::Physical sciences::1.03.00::600",
    "EB": "Social sciences::Economics and Business::5.02.00::600",
    "ES": "Social sciences::Educational sciences::5.03.00::600",
    "LO": "Social sciences::Law::5.05.00::600",
    "MC": "Social sciences::Media and communications::5.08.00::600",
    "OSS": "Social sciences::Other social sciences::5.09.00::600",
    "POLS": "Social sciences::Political science::Political science::5.06.01::600",
    "PSH": "Social sciences::Psychology::5.01.00::600",
    "SEG": "Social sciences::Social and economic geography::5.07.00::600",
    "SOC": "Social sciences::Sociology::Sociology::5.04.01::600"
}

mdfs = {}

for typeName in types:
    mdfs[typeName] = pd.DataFrame()

# Iterating over all collection types in DSpace
for typeName in types:
    print('Mapping ' + typeName)
    for filename in filenames:
        abspath = os.path.join(srcDir, filename + '.csv')
        df = pd.read_csv(abspath)
        temp_df = pd.DataFrame()

        # Generate UUID
        temp_df['id'] = ["\"+\"" for _ in range(len(df))]

        # Mapping field values
        for srcColumn, tarColumn in fieldsMap[typeName].items():
            if not tarColumn:
                temp_df[srcColumn] = ''
                continue
            
            temp_df[srcColumn] = df[tarColumn]

        # Set collection ID
        temp_df['collection'] = collectionIdsMap[typeName]

        # Generating the affiliation based on the filename
        temp_df['dc.affiliation'] = affiliations[filename]

        # Mapping specific cell values
        if typeName in coarTypes:
            for tn, fields in coarTypes.items():
                for fieldNameMap, mappings in fields.items():
                    [tarColumn, srcColumn] = fieldNameMap.split(':')
                    temp_df[tarColumn] = df[srcColumn].map(mappings)

        # Grouping records by genre
        groups = temp_df.groupby('Genre')

        # Split page range into two separate columns
        pageRangeColumns = df['Page Range'].str.split('-', expand=True)
        temp_df['oaire.citation.startPage'] = pageRangeColumns[0]
        temp_df['oaire.citation.endPage'] = pageRangeColumns[1]

        # Map subject columns for publications
        if typeName == 'Publications':
            temp_df['datacite.subject.fos'] = df['Subject'].map(subjects)

        # Splitting the records to the corresponding CSV data frames based on the genre
        for value, group in groups:
            if value in typesMap[typeName]:
                group = group.drop(columns=['Genre', 'Thesis type'])
                mdfs[typeName] = pd.concat([mdfs[typeName], group], ignore_index=True)

# Saving the separate data frames as CSV files
for typeName in types:
    path = os.path.join(tarPath, typeName + '.csv')
    mdfs[typeName].to_csv(path, index=False, encoding='utf-8')

print('Mapped files saved at: ' + tarPath)
