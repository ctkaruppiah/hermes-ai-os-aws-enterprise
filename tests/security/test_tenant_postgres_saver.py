import json


from tests.conftest import bind_tenant_context as set_tenant_context


def test_two_tenants_share_same_thread_id_safely(app_conn):
    shared_thread_id = "thread-shared-wire-001"
    checkpoint_id = "ckpt-0001"

    with app_conn.cursor() as cur:
        # Tenant Alpha writes checkpoint, write, and blob under shared_thread_id
        set_tenant_context(cur, "tenant-alpha")
        cur.execute(
            """
            INSERT INTO checkpoints (
                thread_id, checkpoint_ns, checkpoint_id, checkpoint, metadata
            ) VALUES (%s, '', %s, %s::jsonb, '{"tenant":"alpha"}'::jsonb)
            ON CONFLICT (tenant_id, thread_id, checkpoint_ns, checkpoint_id)
            DO UPDATE SET checkpoint = EXCLUDED.checkpoint;
            """,
            (shared_thread_id, checkpoint_id, json.dumps({"step": 1, "owner": "alpha"})),
        )
        cur.execute(
            """
            INSERT INTO checkpoint_writes (
                thread_id, checkpoint_ns, checkpoint_id, task_id, task_path, idx, channel, type, blob
            ) VALUES (%s, '', %s, 'task-1', '', 0, 'messages', 'json', %s);
            """,
            (shared_thread_id, checkpoint_id, b"alpha-write-blob"),
        )
        cur.execute(
            """
            INSERT INTO checkpoint_blobs (
                thread_id, checkpoint_ns, channel, version, type, blob
            ) VALUES (%s, '', 'messages', 'v1', 'json', %s);
            """,
            (shared_thread_id, b"alpha-channel-blob"),
        )

        # Tenant Beta writes under the EXACT SAME thread_id and checkpoint_id without collision
        set_tenant_context(cur, "tenant-beta")
        cur.execute(
            """
            INSERT INTO checkpoints (
                thread_id, checkpoint_ns, checkpoint_id, checkpoint, metadata
            ) VALUES (%s, '', %s, %s::jsonb, '{"tenant":"beta"}'::jsonb)
            ON CONFLICT (tenant_id, thread_id, checkpoint_ns, checkpoint_id)
            DO UPDATE SET checkpoint = EXCLUDED.checkpoint;
            """,
            (shared_thread_id, checkpoint_id, json.dumps({"step": 2, "owner": "beta"})),
        )
        cur.execute(
            """
            INSERT INTO checkpoint_writes (
                thread_id, checkpoint_ns, checkpoint_id, task_id, task_path, idx, channel, type, blob
            ) VALUES (%s, '', %s, 'task-1', '', 0, 'messages', 'json', %s);
            """,
            (shared_thread_id, checkpoint_id, b"beta-write-blob"),
        )
        cur.execute(
            """
            INSERT INTO checkpoint_blobs (
                thread_id, checkpoint_ns, channel, version, type, blob
            ) VALUES (%s, '', 'messages', 'v1', 'json', %s);
            """,
            (shared_thread_id, b"beta-channel-blob"),
        )

        # Verify Tenant Alpha sees ONLY its own checkpoint, write, and blob
        set_tenant_context(cur, "tenant-alpha")
        cur.execute(
            "SELECT checkpoint->>'owner' FROM checkpoints WHERE thread_id = %s;",
            (shared_thread_id,),
        )
        assert cur.fetchall() == [("alpha",)]

        cur.execute(
            "SELECT blob FROM checkpoint_writes WHERE thread_id = %s;",
            (shared_thread_id,),
        )
        assert cur.fetchall() == [(b"alpha-write-blob",)]

        cur.execute(
            "SELECT blob FROM checkpoint_blobs WHERE thread_id = %s;",
            (shared_thread_id,),
        )
        assert cur.fetchall() == [(b"alpha-channel-blob",)]

        # Verify Tenant Beta sees ONLY its own checkpoint, write, and blob
        set_tenant_context(cur, "tenant-beta")
        cur.execute(
            "SELECT checkpoint->>'owner' FROM checkpoints WHERE thread_id = %s;",
            (shared_thread_id,),
        )
        assert cur.fetchall() == [("beta",)]
