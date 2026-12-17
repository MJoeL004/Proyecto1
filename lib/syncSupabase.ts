import NetInfo from '@react-native-community/netinfo';
import { supabase } from './supabase';
import { getDb } from './offlineDb';

interface OutboxRow {
  id: string;
  table_name: string;
  operation: 'insert' | 'update' | 'delete';
  payload: string;
  created_at: string;
}

export async function syncPendingToSupabase(): Promise<{ syncedCount: number; offline?: boolean }> {
  const netState = await NetInfo.fetch();
  if (!netState.isConnected || netState.isInternetReachable === false) {
    return { syncedCount: 0, offline: true };
  }

  const db = await getDb();
  const pending = await db.getAllAsync<OutboxRow>(
    'SELECT * FROM outbox ORDER BY created_at ASC'
  );

  let syncedCount = 0;

  for (const row of pending) {
    const data = JSON.parse(row.payload);

    try {
      if (row.operation === 'insert' || row.operation === 'update') {
        const { error } = await supabase.from(row.table_name).upsert(data, { onConflict: 'id' });
        if (error) throw error;
      } else if (row.operation === 'delete') {
        const { error } = await supabase.from(row.table_name).delete().eq('id', data.id);
        if (error) throw error;
      }

      await db.withTransactionAsync(async () => {
        await db.runAsync('DELETE FROM outbox WHERE id = ?', [row.id]);
        await db.runAsync('UPDATE items SET synced = 1 WHERE id = ?', [data.id]);
      });

      syncedCount += 1;
    } catch {
      break;
    }
  }

  return { syncedCount };
}
