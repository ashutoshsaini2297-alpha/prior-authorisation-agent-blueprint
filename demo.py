REQUIRED={'patient_reference','payer','procedure','clinical_documentation','estimate'}
def assess(case):
 missing=sorted(k for k in REQUIRED if not str(case.get(k,'')).strip())
 if missing: return {'status':'INCOMPLETE - HUMAN FOLLOW-UP','missing':missing,'next_step':'Request missing administrative documentation; do not infer clinical necessity.'}
 return {'status':'READY FOR HUMAN REVIEW','missing':[],'next_step':'Submit through the payer authorised channel after staff verification.'}
if __name__=='__main__': print(assess({'patient_reference':'SYN-001','payer':'Example Payer','procedure':'Example procedure','clinical_documentation':'synthetic summary','estimate':'INR 25000'}))
