import json,hashlib
from pathlib import Path
def validate(raw,frames):
 errors=[]
 try:obj=json.loads(raw)
 except Exception:return {'status':'reject','errors':['invalid_json']}
 if not isinstance(obj,dict):return {'status':'reject','errors':['not_object']}
 if set(obj)!= {'answer','frame_ids','uncertain'}:errors.append('schema_fields')
 if not isinstance(obj.get('answer'),str) or not obj.get('answer','').strip():errors.append('answer_type_or_empty')
 if type(obj.get('uncertain')) is not bool:errors.append('uncertain_type')
 ids=obj.get('frame_ids');index={x['id']:x for x in frames}
 if not isinstance(ids,list) or not ids:errors.append('references_empty_or_type')
 else:
  if any(type(i) is not str for i in ids):errors.append('reference_type')
  elif len(ids)!=len(set(ids)):errors.append('duplicate_reference')
  for i in ids:
   if type(i) is not str or i not in index:errors.append('unknown_reference');continue
   f=index[i];path=Path(f['path'])
   if not path.is_file():errors.append('missing_source');continue
   if hashlib.sha256(path.read_bytes()).hexdigest()!=f['sha256']:errors.append('source_hash_mismatch')
 return {'status':'reject' if errors else 'structurally_valid_semantics_unverified','errors':sorted(set(errors))}
