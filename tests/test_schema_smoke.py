from poc_engine.schema import Mandate, Artefact, Submission


def test_schema_smoke():
    m = Mandate(
        mandate_id="M-001",
        workstream_type="code",
        title="Test mandate",
    )
    a = Artefact(
        artefact_id="A-001",
        kind="commit",
        title="Test artefact",
    )
    s = Submission(
        submission_id="S-001",
        claimant="tester",
        mandate=m,
        artefacts=[a],
    )

    assert s.mandate.workstream_type == "code"
    assert len(s.artefacts) == 1
