import pandas as pd
import os

srcDir = 'C:/Users/Maker/Desktop/knigi/eprints/eprints'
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
       'Article',
       'Book Section',
       'Monograph',
       'Conference or Workshop Item',
       'Book',
   ],
   'Performances': [
       'Performance',
       'Composition',
       'Image',
       'Video',
       'Audio',
       'Artefact',
       'Show/Exhibition',
   ],
   'Theses': ['Thesis'],
   'Patents': ['Patent'],
   'Projects': ['Project'],
   'Other': [
       'Experiment',
       'Teaching Resource',
       'Other',
       'Dataset',
   ]
}

coarTypes = {
    'Publications': {
        'dc.type:genre': {
            'Article': 'text::journal::journal article::publication-coar-types:c_6501::600',
            'Book Section': 'text::book::book part::publication-coar-types:c_3248',
            'Monograph': 'text::monograph::publication-coar-types:c_0002',
            'Conference or Workshop Item': 'text::conference output::publication-coar-types:c_c94f',
            'Book': 'text::book::publication-coar-types:c_2f33',
        }
    },
##    'Theses': {
##        'dc.type:thesisType': {
##            'Bachelor': 'thesis::bachelor thesis::thesis-coar-types:c_7a1f',
##            'Doctoral': 'thesis::doctoral thesis::thesis-coar-types:c_db06',
##            'Master': 'thesis::master thesis::thesis-coar-types:c_bdcc',
##        }
##    }
}

fieldsMap = {
    'Publications': {
        'id': '',
        'collection': '',
        'datacite.subject.fos': '',
        'dc.city': '',
        'genre': 'genre',
        'dc.contributor.author': 'authors',
        'dc.contributor.editor': '',
        'dc.country': '',
        'dc.date.accessioned': '',
        'dc.date.available': '',
        'dc.date.issued': 'dateIssued',
        'dc.description.abstract': 'abstract',
        'dc.description.provenance[en]': '',
        'dc.fieldofresearch': '',
        'dc.identifier.doi': '',
        'dc.identifier.isbn': '',
        'dc.identifier.uri': '',
        'dc.impactfactor.scopus': '',
        'dc.impactfactor.wos': '',
        'dc.ispublished.scopus': '',
        'dc.ispublished.wos': '',
        'dc.language.iso': '',
        'dc.publisher': '',
        'dc.quartile.scopus': '',
        'dc.quartile.wos': '',
        'dc.relation.ispartof': '',
        'dc.relation.issn': '',
        'dc.relation.journal': '',
        'dc.subject': '',
        'dc.title': 'title',
        'dc.title[en]': '',
        'dc.type': '',
        'dspace.entity.type': '',
        'oaire.citation.endPage': '',
        'oaire.citation.issue': '',
        'oaire.citation.startPage': '',
        'oaire.citation.volume': '',
        'oairecerif.author.affiliation': '',
        'oairecerif.editor.affiliation': '',
    },
    'Performances': {
        'id': '',
        'collection': '',
        'genre': 'genre',
        'crisevent.organizerou': '',
        'dc.date.accessioned': '',
        'dc.date.available': '',
        'dc.description.provenance[en]': '',
        'dc.identifier.uri': '',
        'dc.title': '',
        'dc.type': '',
        'dspace.entity.type': '',
        'oairecerif.acronym': '',
        'oairecerif.event.country': '',
        'oairecerif.event.endDate': '',
        'oairecerif.event.place': '',
        'oairecerif.event.startDate': '',
    },
    'Theses': {
        'id': '',
        'collection': '',
        'genre': 'genre',
        'dc.affiliation': '',
        'dc.city': '',
        'dc.contributor.author': 'authors',
        'dc.country': '',
        'dc.date.accessioned': '',
        'dc.date.available': '',
        'dc.date.issued': 'dateIssued',
        'dc.description.provenance[en]': '',
        'dc.fieldofresearch': '',
        'dc.identifier.doi': '',
        'dc.identifier.uri': '',
        'dc.relation.journal': '',
        'dc.title': '',
        'dc.type': '',
        'dspace.entity.type': '',
        'oaire.citation.endPage': '',
        'oaire.citation.issue': '',
        'oaire.citation.startPage': '',
        'oaire.citation.volume': '',
        'oairecerif.author.affiliation': '',
    },
    'Patents': {
        'id': '',
        'collection': '',
        'genre': 'genre',
        'datacite.subject.fos': '',
        'dc.contributor.author': 'authors',
        'dc.date.accessioned': '',
        'dc.date.available': '',
        'dc.description.abstract': 'abstract',
        'dc.description.provenance[en]': '',
        'dc.identifier.uri': '',
        'dc.title': '',
        'dc.type': '',
        'dcterms.dateAccepted': '',
        'dspace.entity.type': '',
        'oairecerif.author.affiliation': '',
    },
    'Projects': {
        'id': '',
        'collection': '',
        'genre': 'genre',
        'crispj.coordinator': '',
        'crispj.investigator': '',
        'crispj.openaireid': '',
        'datacite.subject.fos': '',
        'dc.date.accessioned': '',
        'dc.date.available': '',
        'dc.description.abstract': 'abstract',
        'dc.description.provenance[en]': '',
        'dc.identifier.uri': '',
        'dc.title': '',
        'dc.type': '',
        'dspace.entity.type': '',
        'oairecerif.acronym': '',
        'oairecerif.project.endDate': '',
        'oairecerif.project.startDate': '',
    },
    'Other': {
        'abstract': 'abstract',
        'authors': 'authors',
        'dateIssued': 'dateIssued',
        'genre': 'genre',
        'objid': 'objid',
        'title': 'title',
        'typeOfResource': 'typeOfResource',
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

mdfs = {}

for typeName in types:
    mdfs[typeName] = pd.DataFrame()

# Creating a separate data frame for all collection types in DSpace
for typeName in types:
    mdf = pd.DataFrame()
    print('Mapping ' + typeName)
    
# Iterating over all collection types in DSpace
for typeName in types:
    for filename in filenames:
        abspath = os.path.join(srcDir, filename + '.csv')
        df = pd.read_csv(abspath)
        temp_df = pd.DataFrame()

        # Mapping field values
        for srcColumn, tarColumn in fieldsMap[typeName].items():
            
            if not tarColumn:
                temp_df[srcColumn] = ''
                continue
            
            temp_df[srcColumn] = df[tarColumn]

        # Generating the affiliation based on the filename
        temp_df['dc.affiliation'] = affiliations[filename]

        # Mapping specific cell values
        if typeName in coarTypes:
            for tn, fields in coarTypes.items():
                for fieldNameMap, mappings in fields.items():
                    [tarColumn, srcColumn] = fieldNameMap.split(':')
                    temp_df[tarColumn] = df[srcColumn].map(mappings)

        # Grouping records by genre
        groups = temp_df.groupby('genre')

        # Splitting the records to the corresponding CSV data frames based on the genre
        for value, group in groups:
            if value in typesMap[typeName]:
                group = group.drop(columns=['genre'])
                mdfs[typeName] = pd.concat([mdfs[typeName], group], ignore_index=True)

# Saving the separate data frames as CSV files
for typeName in types:
    path = os.path.join(tarPath, typeName + '.csv')
    mdfs[typeName].to_csv(path, index=False)

print('Mapped files saved at: ' + tarPath)
