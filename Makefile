.PHONY: test links validate gates doctor learn

test:
	python3 -m unittest discover -s tools/tests -v
	python3 onboarding/test_kit.py

links:
	python3 scripts/check_links.py

validate:
	python3 tools/icm_status.py --root examples/beacon validate
	python3 tools/icm_status.py --root examples/quarry validate
	python3 tools/icm_status.py --root examples/pocket validate
	python3 tools/icm_status.py --root examples/relay validate

gates:
	python3 tools/icm_gate.py --root examples/beacon --step 05
	python3 tools/icm_gate.py --root examples/quarry --step 05
	python3 tools/icm_gate.py --root examples/pocket --step 05
	python3 tools/icm_gate.py --root examples/relay --step 05

doctor:
	python3 tools/omp_doctor.py --project .

learn:
	python3 tools/omp_learn.py path
