"""Commit imported OCR sidecars together with the library operation in project.json."""
import json
import os
import re

from . import material_text
from .library import atomic_json, ocr_size


JOURNAL = '.library-ocr.tmp'


def stage(store, pid, document, version, pending, records):
    roles = (('original', 'original' if document['mode'] == 'prepare' else 'ready'),
             ('translation', 'translation'))
    for project_role, library_role in roles:
        part = document.get(project_role)
        for record in version.get('ocr', {}).get(library_role, []):
            if not part or part['sha256'] != record['source']:
                continue
            source, page = record['source'], record['page']
            local = material_text.read_record(store, pid, source, page)
            if local and local['confirmed']:
                continue
            name = material_text.record_name(source, page)
            if name in records:
                previous = json.loads((pending / name).read_bytes())
                if previous['lines'] != record['lines'] or previous['language'] != record['language']:
                    raise ValueError('У версий одного PDF разные правки OCR. Добавьте нужную версию первой.')
                continue
            if ocr_size(record) > material_text.OCR_LIMIT:
                raise ValueError('Файл распознавания слишком большой.')
            atomic_json(pending / name, record)
            records[name] = record['revision']


def finish(store, project):
    """A committed project rolls forward. Before commit only temporary files exist."""
    folder = store.folder(project['id'])
    marker = folder / JOURNAL
    journal = json.loads(marker.read_bytes())
    committed = journal['token'] in project.get('library_operations', {})
    for name, revision in journal['records'].items():
        match = re.fullmatch(material_text.OCR_MEMBER, name)
        if not match:
            raise ValueError('Повреждён список переносимых страниц OCR.')
        staged = folder / ('.library-' + name + '.tmp')
        if not committed:
            staged.unlink(missing_ok=True)
        elif staged.exists():
            os.replace(staged, folder / name)
        else:
            source, page = match.groups()
            saved = material_text.read_record(store, project['id'], source, int(page))
            if not saved or saved['revision'] != revision:
                raise ValueError('Не найден сохранённый текст OCR для завершения импорта.')
    marker.unlink()


def commit(store, project, token, pending, records):
    if not records:
        store.save(project)
        return
    folder = store.folder(project['id'])
    atomic_json(folder / JOURNAL, {'token': token, 'records': records})
    try:
        for name in records:
            os.replace(pending / name, folder / ('.library-' + name + '.tmp'))
        store.save(project)
    except Exception:
        store.load(project['id'])  # Resolve the journal against the durable project.
        raise
    finish(store, project)
