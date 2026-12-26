"""Regression cases using synthetic data only. No network or credentials needed."""
import hashlib
import unittest

from sync_profile import Editor, METRICS, source_sections


def translated(text):
    return 'New English text'


class SyncTests(unittest.TestCase):
    def test_bio_and_manual_translation(self):
        old={'papers':[],'bio':[['以前','Reviewed']],
             'sourceEnglish':[hashlib.sha256(b'Reviewed').hexdigest()[:20]]}
        edit=Editor(old,translated)
        edit.bio(['修订'],['Reviewed'])
        self.assertEqual(edit.data['bio'],[['修订','New English text']])
        second=Editor(edit.data,translated)
        second.bio(['修订'],['Reviewed'])
        self.assertEqual(second.data,edit.data)
        second.bio(['修订'],['User revision'])
        self.assertEqual(second.data['bio'],[['修订','User revision']])

    def test_publication(self):
        legend={'text':'橙色字体表示作者身份','roles':dict(equal=['a'],undergraduate=['b'],graduate=['c'])}
        def row(title):
            return dict(text='作者*. (2026). '+title+'. 示例期刊, 1(2), 3-4. (SSCI Q1, IF = 3.1)',roles={},doi=None)
        old={'papers':[],'studentAuthors':{}}
        current=Editor(old,translated)
        current.publications([legend,{'text':'2026'},row('原题')])
        paper=current.data['papers'][0]
        self.assertNotIn('doi',paper)
        self.assertNotIn('metrics',paper)
        paper['doi']='10.13342/example'
        edit=Editor(current.data,translated)
        edit.publications([legend,{'text':'2026'},row('新题')])
        self.assertEqual(edit.data['papers'][0]['doi'],paper['doi'])
        self.assertEqual(edit.data['papers'][0]['title'],'新题')
        self.assertEqual(edit.data['papers'][0]['translation'],'New English text')

    def test_completion(self):
        edit=Editor({'papers':[],'projects':[]},translated)
        prefix='2025.01-2026.07，资助单位（EX123），项目名，主持，'
        edit.projects(['已结项项目',prefix+'2026.11 结项'])
        self.assertEqual(edit.data['projects'][0]['completed'],'2026.11')
        edit.projects(['已结项项目',prefix+'已结项（项目止月 2026.07）'])
        self.assertTrue(edit.data['projects'][0]['usePeriodEnd'])
        for status in ('暂未结项','2026.09 和 2026.11 结项','在研'):
            with self.assertRaises(ValueError):edit.projects(['已结项项目',prefix+status])

    def test_fail_closed(self):
        with self.assertRaises(ValueError):
            source_sections([{'text':'延安大学'},{'text':'返回页首'}])
        for value in ('影响因子','SSCI Q1','CAS Tier 2','IF：4.9','中科院 3 区','SSCI一区','Journal metrics'):
            self.assertRegex(value,METRICS)


if __name__=='__main__':
    unittest.main()
