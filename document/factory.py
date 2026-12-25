from .products import DocumentType,DocumentProcessor,PresentationDocumentProcessor,SpreadsheetDocumentProcessor,TextDocumentProcessor

class DocumentFactory:
    @staticmethod
    def create_document(document_type,document_name):
        if document_type==DocumentType.PRESENTATION:
            return PresentationDocumentProcessor(document_name)
        elif document_type==DocumentType.SPREADSHEET:
            return SpreadsheetDocumentProcessor(document_name)
        elif document_type==DocumentType.TEXT:
            return TextDocumentProcessor(document_name)
