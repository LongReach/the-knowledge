// DoubleTap Studios
// Programmer's Test
//
// Created: October 12, 1999
// Last Revision: March 08, 2009

// Please attempt all questions on this test.  Type your answers immediately
// after the questions.  If you are unable to solve a problem, typing your
// thoughts as you attempted the problem is useful.  However, writing code is
// more useful.

// You will have one hour to complete this test.


// - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
// (1) Consider the following important infinite sequence of numbers:
// 
// 1, 1, 2, 3, 5, 8, 13, 21, 34, ...
// 
// where the zeroth element is 1, the first element is 1, the second element is
// 2, etc.

// (1a) [3] Write an iterative (non-recursive) function to return the Nth
// element in this sequence using this function prototype:
int isequence(int index)
{
	//ANSWER 1a - HERE
}

// (For example, sequence(3) would return 3, as 3 is the third element in the
// list, counting from 0.)

// (1b) [3] Write a recursive function to return the Nth element in this 
// sequence using this function prototype:
int sequence(int index)
{
	//ANSWER 1b - HERE
}

// (1c) [4] Which implementation is faster?  Why?  What are the key
// differences?  Quantify the difference in speed.

	//ANSWER 1c - HERE


// - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
// (2) [10] You are writing some code for a 3D shooter.  You need to
// determine if someone should fire on its target.  You are told that
// the attacker should fire on its target if:
// 
// 1. The attacker is within FIRE_RANGE units of the target
// 2. The target is in front of the attacker 
// 
// Assume you are giving the following functions:

typedef struct vector {
	float x, y, z;
} vector;

typedef struct matrix {
	vector rvec;	// right unit vector
	vector uvec;	// up unit vector
	vector fvec;	// foward unit vector
} matrix;
// return dot product of vector v1 and v2
float vec_dotproduct(vector *v1, vector *v2);
// return magnitude of vector
float vec_magnitude(vector *v);
// normalize the vector v
void vec_normalize(vector *v);
// subtract v2 from v1, putting the result in out
void vec_subtract(vector *out, vector *v1, vector *v2);

// Complete this function, returning 1 if the attacker should 
// fire on its target, otherwise return 0.  All positions are 
// in global coordinates.
int attacker_should_fire(matrix *attacker_orient, vector *attacker_pos,
		vector *target_pos)
{
	//ANSWER 2 - HERE

}

// - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
// (3) As part of a frequently executed AI routine, you need to build a data
// structure containing the IDs of all the monsters that are within 20 meters
// of the player. There are up to 100 monsters per level, so there may be 0 to
// 100 monsters that meet this criterion. The order of elements in this data
// structure is unimportant.

// (3a) [5] What are the advantages and disadvantages of collecting this data
// in (A) an array, and (B) a linked list with dynamically allocated
// nodes.

	//ANSWER 3a - HERE

// (3b) [5] Which would you choose?

	//ANSWER 3b - HERE



// - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
// (4) [10] Write a function to remove the specified node from a linked list
//
// Be sure to deal with all degenerate cases.

typedef struct node {
	int	value;
	node	*next;
} node;

void delete_node( node *pHeadNode, node *pNodeToDelete )
{
	//ANSWER 4 - HERE
}

// EOF

