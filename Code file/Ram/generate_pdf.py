import pypandoc

output = pypandoc.convert_file('report.md', 'pdf', outputfile='report.pdf')
print("PDF generated:", output)
