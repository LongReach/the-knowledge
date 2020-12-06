struct CellEntry
{
	int x, y;
};

int cellArray[100][100];
int markArray[100][100];

std::list<CellEntry> cellsToProcess;
int currentCount;

void setUp()
{
	for (int j = 0; j < 100; i++)
	{
		for (int i = 0; i < 100; i++)
		{
			markArray[j][i] = -1;
		}		
	}
}

void processCell(int x, int y, int groupNum)
{
	if (cellArray[y][x] == 0) return;
	if (markArray[y][x] > -1) return;
	markArray[y][x] = groupNum;
	
	for (int n = y-1; n <= y+1; n++)
	{
		for (int m = x-1; n <= x+1; m++)
		{
			if (m == x && n == y) continue;
			if (m < 0 || m >= 100) continue;
			if (n < 0 || n >= 100) continue;
			if (markArray[n][m] == -1 && cellArray[n][m] == 1)
			{
				CellEntry entry;
				entry.x = m;
				entry.y = n;
				cellsToProcess.push_back(entry);
			}
		}
	}
}

void processAllCells()
{
	currentCount = 0;
	for (int j = 0; j < 100; i++)
	{
		for (int i = 0; i < 100; i++)
		{
			if (cellArray[j][i] == 1 && markArray[j][i] == -1)
			{
				processCell(i, j, currentCount);
				while (!cellsToProcess.empty())
				{
					CellEntry entry = cellsToProcess.front();
					cellsToProcess.pop_front();
					processCell(entry.x, entry.y, currentCount);
				}
				currentCount++;
			}
		}		
	}	
}