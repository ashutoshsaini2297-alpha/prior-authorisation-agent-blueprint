import unittest
from demo import assess
class WorkflowTests(unittest.TestCase):
 def test_missing_docs_blocks(self): self.assertTrue(assess({'payer':'X'})['missing'])
 def test_complete_case_routes_to_human(self): self.assertEqual(assess({'patient_reference':'SYN-1','payer':'X','procedure':'Y','clinical_documentation':'Z','estimate':'100'})['status'],'READY FOR HUMAN REVIEW')
if __name__=='__main__': unittest.main()
