import pandas as pd
import os

types = [
    'Publications',
    'Performances',
    'Theses',
    'Patents',
    'Projects',
    'Other',
]

typesMap = {
    'Article': 'Publications',
    'Book Section': 'Publications',
    'Monograph': 'Publications',
    'Conference or Workshop Item': 'Publications',
    'Book': 'Publications',
    'Performance': 'Performances',
    'Composition': 'Performances',
    'Image': 'Performances',
    'Video': 'Performances',
    'Audio': 'Performances',
    'Artefact': 'Performances',
    'Show/Exhibition': 'Performances',
    'Thesis': 'Theses',
    'Patent': 'Patents',
    'Project': 'Projects',
    'Experiment': 'Other',
    'Teaching Resource': 'Other',
    'Other': 'Other',
    'Dataset': 'Other',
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

srcDir = 'C:/Users/Maker/Desktop/knigi/eprints/eprints'
tarPath = 'C:/Users/Maker/Desktop/knigi/'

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
    mdf = pd.DataFrame()

    for filename in filenames:
        abspath = os.path.join(srcDir, filename + '.csv')
        print('Mapping ' + abspath)
        df = pd.read_csv(abspath)

        temp_df = pd.DataFrame()
        
        temp_df['dc.affiliation'] = affiliations[filename]

        for srcColumn, tarColumn in fieldsMap[typeName].items():
            
            if not tarColumn:
                temp_df[srcColumn] = ''
                continue
            
            temp_df[srcColumn] = df[tarColumn]

        groups = temp_df.groupby('genre')

        for value, group in groups:
            group = group.drop(columns=['genre'])
            mdf = pd.concat([mdf, group], ignore_index=True)
    
    path = os.path.join(tarPath, typeName + '.csv')
    mdf.to_csv(path, index=False)








##for filename in filenames:
##    abspath = os.path.join(srcDir, filename + '.csv')
##    print('Mapping ' + abspath)
##    df = pd.read_csv(abspath)
##
##    temp_df = pd.DataFrame()
##    
##    temp_df['dc.affiliation'] = affiliations[filename]
##
##    for srcColumn, tarColumn in fieldsMap.items():
##        
##        if not tarColumn:
##            temp_df[srcColumn] = ''
##            continue
##        
##        temp_df[srcColumn] = df[tarColumn]
##
##    groups = temp_df.groupby('genre')
##
##    for value, group in groups:
##        group = group.drop(columns=['genre'])
##        t = typesMap[value]
##        mdfs[t] = pd.concat([mdfs[t], group], ignore_index=True)
##
##for typeName in types:
##    path = os.path.join(tarPath, typeName + '.csv')
##    mdfs[typeName].to_csv(path, index=False)


print('Mapped file saved at: ' + tarPath)
